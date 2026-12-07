<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>WHY? · Flush Journey · __T__</title>
<style>
@font-face{font-family:'Archivo Black';src:url(../../engine/fonts/ArchivoBlack-Regular.ttf)}
@font-face{font-family:'Space Mono';src:url(../../engine/fonts/SpaceMono-Bold.ttf);font-weight:700}
@font-face{font-family:'WhyTelugu';src:url(../../engine/fonts/WhyTeluguBlack.ttf);font-weight:900}
html,body{margin:0;background:#07080a;overflow:hidden}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden}
canvas#c{position:absolute;inset:0;width:1080px;height:1920px}
#ui{position:absolute;inset:0;pointer-events:none}
#bar{position:fixed;left:0;right:0;bottom:0;padding:10px;background:#111;color:#ccc;font:14px sans-serif;display:flex;gap:10px}
.render #bar{display:none}
</style></head><body>
<div id="stage"><canvas id="c" width="1080" height="1920"></canvas><div id="ui"></div></div>
<div id="bar"><button id="play">Play</button><input id="seek" type="range" min="0" max="10" step="0.02" value="0" style="flex:1"></div>
<script type="importmap">{"imports":{"three":"../../engine3d/vendor/three.module.min.js"}}</script>
<script type="module" src="__J__.js"></script>
</body></html>
