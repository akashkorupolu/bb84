import React from "react";

export default function Controls({ onRun, onToggle, eve }) {
  return (
    <div className="card">
      <h2>⚙️ Controls</h2>

      <button onClick={onRun}>Run BB84</button>

      <div style={{ marginTop: "10px" }}>
        <label>
          <input
            type="checkbox"
            checked={eve}
            onChange={(e) => onToggle(e.target.checked)}
          />
          Enable Eve Attack
        </label>
      </div>
    </div>
  );
}