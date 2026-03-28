import React from "react";

export default function TableView({ data }) {
  if (!data) return null;
// TODO: This is a bit of a hack to get the data in the right format. We should probably have a better way to do this.
  return (
    <div className="card">
      <h2>🔍 Details</h2>

      <table>
        <thead>
          <tr>
            <th>Index</th>
            <th>Alice Bit</th>
            <th>Alice Basis</th>
            <th>Bob Basis</th>
            <th>Bob Result</th>
          </tr>
        </thead>

        <tbody>
          {data.alice_bits.map((bit, i) => (
            <tr key={i}>
              <td>{i}</td>
              <td>{bit}</td>
              <td>{data.alice_bases[i]}</td>
              <td>{data.bob_bases[i]}</td>
              <td>{data.bob_results[i]}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}