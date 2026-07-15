import React, { useEffect, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { updateField, resetForm } from '../store/interactionSlice';
import { fetchHCPs, createInteraction } from '../api/api';

function InteractionForm() {
  const dispatch = useDispatch();
  const form = useSelector((state) => state.interaction);

  const [hcps, setHcps] = useState([]);

  // load the HCP list once when the screen opens, for the dropdown
  useEffect(() => {
    fetchHCPs().then(setHcps).catch(() => setHcps([]));
  }, []);

  const handleChange = (field) => (e) => {
    dispatch(updateField({ field, value: e.target.value }));
  };

  const handleSubmit = async () => {
    if (!form.hcp_id) {
      alert('Please select an HCP first');
      return;
    }
    try {
      await createInteraction({
        hcp_id: Number(form.hcp_id),
        interaction_type: form.interaction_type,
        attendees: form.attendees,
        topics_discussed: form.topics_discussed,
        materials_shared: form.materials_shared,
        samples_distributed: form.samples_distributed,
        sentiment: form.sentiment,
        outcomes: form.outcomes,
        follow_up_actions: form.follow_up_actions,
      });
      alert('Interaction logged successfully!');
      dispatch(resetForm());
    } catch (err) {
      alert('Something went wrong while saving. Please try again.');
    }
  };

  return (
    <div className="card form-card">
      <div className="card-title">Interaction Details</div>

      <div className="field-row">
        <div className="field">
          <label>HCP Name</label>
          <select value={form.hcp_id} onChange={handleChange('hcp_id')}>
            <option value="">Search or select HCP...</option>
            {hcps.map((h) => (
              <option key={h.id} value={h.id}>
                {h.name} ({h.specialty})
              </option>
            ))}
          </select>
        </div>
        <div className="field">
          <label>Interaction Type</label>
          <select value={form.interaction_type} onChange={handleChange('interaction_type')}>
            <option>Meeting</option>
            <option>Call</option>
            <option>Email</option>
          </select>
        </div>
      </div>

      <div className="field-row">
        <div className="field">
          <label>Attendees</label>
          <input
            placeholder="Enter names or search..."
            value={form.attendees}
            onChange={handleChange('attendees')}
          />
        </div>
      </div>

      <div className="field-row">
        <div className="field">
          <label>Topics Discussed</label>
          <textarea
            rows={3}
            placeholder="Enter key discussion points..."
            value={form.topics_discussed}
            onChange={handleChange('topics_discussed')}
          />
        </div>
      </div>

      <div className="field-row">
        <div className="field">
          <label>Materials Shared</label>
          <input
            placeholder="e.g., Product X brochure"
            value={form.materials_shared}
            onChange={handleChange('materials_shared')}
          />
        </div>
        <div className="field">
          <label>Samples Distributed</label>
          <input
            placeholder="e.g., OncoBoost sample"
            value={form.samples_distributed}
            onChange={handleChange('samples_distributed')}
          />
        </div>
      </div>

      <div className="field-row">
        <div className="field">
          <label>Observed / Inferred HCP Sentiment</label>
          <div className="sentiment-options">
            {['Positive', 'Neutral', 'Negative'].map((option) => (
              <label key={option}>
                <input
                  type="radio"
                  name="sentiment"
                  value={option}
                  checked={form.sentiment === option}
                  onChange={handleChange('sentiment')}
                />
                {option}
              </label>
            ))}
          </div>
        </div>
      </div>

      <div className="field-row">
        <div className="field">
          <label>Outcomes</label>
          <textarea
            rows={2}
            placeholder="Key outcomes or agreements..."
            value={form.outcomes}
            onChange={handleChange('outcomes')}
          />
        </div>
      </div>

      <div className="field-row">
        <div className="field">
          <label>Follow-up Actions</label>
          <textarea
            rows={2}
            placeholder="Enter next steps or tasks..."
            value={form.follow_up_actions}
            onChange={handleChange('follow_up_actions')}
          />
        </div>
      </div>

      {form.aiSuggestedFollowUps.length > 0 && (
        <div className="suggestions-box">
          <strong>AI Suggested Follow-ups:</strong>
          {form.aiSuggestedFollowUps.map((s, idx) => (
            <div key={idx}>+ {s}</div>
          ))}
        </div>
      )}

      <button className="submit-btn" onClick={handleSubmit}>
        Log Interaction
      </button>
    </div>
  );
}

export default InteractionForm;
