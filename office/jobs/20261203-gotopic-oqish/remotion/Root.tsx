import React from 'react';
import { Composition } from 'remotion';
import { Ism, DURATION } from './Ism';
import { Oqish, OQ_DURATION } from './Oqish';

export const Root: React.FC = () => (
  <>
    <Composition id="Ism" component={Ism} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Oqish" component={Oqish} durationInFrames={OQ_DURATION} fps={30} width={1080} height={1920} />
  </>
);
