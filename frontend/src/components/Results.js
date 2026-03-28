import React from "react";

export default function Results({ data }) {
  if (!data) return <p>No data yet</p>;

  return (
    <div className="card">
      <h2>📊 Results</h2>

      <p><b>Error Rate:</b> {data.error_rate.toFixed(2)}%</p>

      <p>
        <b>Status:</b>{" "}
        {data.eve_detected
          ? "⚠️ Eavesdropper Detected"
          : "✅ Secure Communication"}
      </p>

      {data.final_key && (
        <p><b>🔑 Final Key:</b> {data.final_key}</p>
      )}
    </div>
  );
}