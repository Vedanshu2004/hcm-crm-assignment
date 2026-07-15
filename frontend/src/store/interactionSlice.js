import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  hcp_id: '',
  interaction_type: 'Meeting',
  attendees: '',
  topics_discussed: '',
  materials_shared: '',
  samples_distributed: '',
  sentiment: 'Neutral',
  outcomes: '',
  follow_up_actions: '',
  aiSuggestedFollowUps: [],
};

const interactionSlice = createSlice({
  name: 'interaction',
  initialState,
  reducers: {
    updateField: (state, action) => {
      const { field, value } = action.payload;
      state[field] = value;
    },
    setAiSuggestedFollowUps: (state, action) => {
      state.aiSuggestedFollowUps = action.payload;
    },
    resetForm: () => initialState,
  },
});

export const { updateField, setAiSuggestedFollowUps, resetForm } = interactionSlice.actions;
export default interactionSlice.reducer;
