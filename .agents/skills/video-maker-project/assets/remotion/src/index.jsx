import React from 'react';
import { AbsoluteFill, Composition, registerRoot } from 'remotion';

function Starter({ title }) {
  return (
    <AbsoluteFill style={{
      alignItems: 'center',
      backgroundColor: '#15232b',
      color: '#f2f7f5',
      font: '600 48px system-ui',
      justifyContent: 'center',
    }}>
      {title}
    </AbsoluteFill>
  );
}

function Root() {
  return (
    <Composition
      id="Video"
      component={Starter}
      width={1280}
      height={720}
      fps={30}
      durationInFrames={60}
      defaultProps={{ title: 'Video Maker' }}
    />
  );
}

registerRoot(Root);
