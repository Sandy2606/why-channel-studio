import { Composition } from "remotion";
import { Main } from "./Main";
import { DURATION } from "./scenes/01-ice-floats";
export const Root = () => (
  <Composition id="Main" component={Main} durationInFrames={Math.round(DURATION * 30)} fps={30} width={1080} height={1920} />
);
