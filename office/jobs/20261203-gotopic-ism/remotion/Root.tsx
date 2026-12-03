import React from 'react';
import { Composition } from 'remotion';
import { Ism, DURATION } from './Ism';

export const Root: React.FC = () => (
  <Composition id="Ism" component={Ism} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
);
