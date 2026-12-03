import React from 'react';
import { Composition } from 'remotion';
import { Ism, DURATION } from './Ism';
import { Oqish, OQ_DURATION } from './Oqish';
import { Oy, OY_DURATION } from './Oy';
import { Ismim, ISMIM_DURATION } from './Ismim';
import { Soxta, SOXTA_DURATION } from './Soxta';

export const Root: React.FC = () => (
  <>
    <Composition id="Ism" component={Ism} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Oqish" component={Oqish} durationInFrames={OQ_DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Oy" component={Oy} durationInFrames={OY_DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Ismim" component={Ismim} durationInFrames={ISMIM_DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Soxta" component={Soxta} durationInFrames={SOXTA_DURATION} fps={30} width={1080} height={1920} />
  </>
);
