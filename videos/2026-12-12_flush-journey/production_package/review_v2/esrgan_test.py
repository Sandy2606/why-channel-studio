"""Feasibility check only: Real-ESRGAN x4plus (BSD-3) on CPU for the 543x724 HYD candidates."""
import sys, torch, torch.nn as nn, torch.nn.functional as F
import numpy as np
from PIL import Image


class RDB5(nn.Module):
    def __init__(s, nf=64, gc=32):
        super().__init__()
        s.conv1 = nn.Conv2d(nf, gc, 3, 1, 1); s.conv2 = nn.Conv2d(nf + gc, gc, 3, 1, 1)
        s.conv3 = nn.Conv2d(nf + 2 * gc, gc, 3, 1, 1); s.conv4 = nn.Conv2d(nf + 3 * gc, gc, 3, 1, 1)
        s.conv5 = nn.Conv2d(nf + 4 * gc, nf, 3, 1, 1); s.l = nn.LeakyReLU(0.2, True)

    def forward(s, x):
        x1 = s.l(s.conv1(x)); x2 = s.l(s.conv2(torch.cat((x, x1), 1)))
        x3 = s.l(s.conv3(torch.cat((x, x1, x2), 1))); x4 = s.l(s.conv4(torch.cat((x, x1, x2, x3), 1)))
        return s.conv5(torch.cat((x, x1, x2, x3, x4), 1)) * 0.2 + x


class RRDB(nn.Module):
    def __init__(s, nf=64):
        super().__init__(); s.rdb1 = RDB5(nf); s.rdb2 = RDB5(nf); s.rdb3 = RDB5(nf)

    def forward(s, x):
        return s.rdb3(s.rdb2(s.rdb1(x))) * 0.2 + x


class RRDBNet(nn.Module):
    def __init__(s, nf=64, nb=23):
        super().__init__()
        s.conv_first = nn.Conv2d(3, nf, 3, 1, 1)
        s.body = nn.Sequential(*[RRDB(nf) for _ in range(nb)])
        s.conv_body = nn.Conv2d(nf, nf, 3, 1, 1)
        s.conv_up1 = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_up2 = nn.Conv2d(nf, nf, 3, 1, 1)
        s.conv_hr = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_last = nn.Conv2d(nf, 3, 3, 1, 1)
        s.l = nn.LeakyReLU(0.2, True)

    def forward(s, x):
        f = s.conv_first(x); f = f + s.conv_body(s.body(f))
        f = s.l(s.conv_up1(F.interpolate(f, scale_factor=2, mode='nearest')))
        f = s.l(s.conv_up2(F.interpolate(f, scale_factor=2, mode='nearest')))
        return s.conv_last(s.l(s.conv_hr(f)))


def main(weights, src, dst):
    torch.set_num_threads(max(1, torch.get_num_threads()))
    net = RRDBNet(); sd = torch.load(weights, map_location='cpu')
    net.load_state_dict(sd.get('params_ema', sd.get('params', sd)), strict=True); net.eval()
    img = np.asarray(Image.open(src).convert('RGB')).astype(np.float32) / 255.
    x = torch.from_numpy(img).permute(2, 0, 1)[None]
    tile, pad, sc = 192, 10, 4
    _, _, H, W = x.shape; out = torch.zeros(1, 3, H * sc, W * sc)
    with torch.no_grad():
        for y in range(0, H, tile):
            for x0 in range(0, W, tile):
                ys, xs = max(y - pad, 0), max(x0 - pad, 0)
                ye, xe = min(y + tile + pad, H), min(x0 + tile + pad, W)
                o = net(x[:, :, ys:ye, xs:xe])
                oy, ox = (y - ys) * sc, (x0 - xs) * sc
                th, tw = (min(y + tile, H) - y) * sc, (min(x0 + tile, W) - x0) * sc
                out[:, :, y * sc:y * sc + th, x0 * sc:x0 * sc + tw] = o[:, :, oy:oy + th, ox:ox + tw]
    Image.fromarray((out[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)).save(dst)


if __name__ == '__main__':
    main(*sys.argv[1:4])
