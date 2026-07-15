import React from 'react';
import InteractionForm from './InteractionForm';
import AIChatPanel from './AIChatPanel';

function LogInteractionScreen() {
  return (
    <div>
      <div className="screen-title">Log HCP Interaction</div>
      <div className="log-interaction-layout">
        <InteractionForm />
        <AIChatPanel />
      </div>
    </div>
  );
}

export default LogInteractionScreen;
