import { useState } from 'react'
import { BrowserRouter as Router, Route, Routes } from "react-router-dom";
import TestConfigurator from "./pages/TestConfigurator";

const HomePage = () => <div>Welcome to the Automated Test System</div>;

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/test-config" element={<TestConfigurator />} />
      </Routes>
    </Router>
  );
}

export default App;
