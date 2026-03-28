import React, { useState } from "react";
import { runSimulation, toggleEve } from "./api";
import Controls from "./components/Controls";
import Results from "./components/Results";
import TableView from "./components/TableView";
import "./styles.css";

function App() {
  const [data, setData] = useState(null);
  const [eve, setEve] = useState(false);

  const handleRun = async () => {
    const res = await runSimulation();
    setData(res.data);
  };

  const handleToggle = async (value) => {
    setEve(value);
    await toggleEve(value);
  };

  return (
    <div className="container">
      <h1>🔐 BB84 Quantum Key Distribution</h1>

      <Controls onRun={handleRun} onToggle={handleToggle} eve={eve} />

      <Results data={data} />

      <TableView data={data} />
    </div>
  );
}

export default App;
