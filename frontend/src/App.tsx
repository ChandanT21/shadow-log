import { BrowserRouter, Routes, Route, NavLink } from "react-router-dom";
import Dashboard from "./pages/Dashboard";
import QuestBoard from "./pages/QuestBoard";
import "./App.css";

function App() {
  return (
    <BrowserRouter>
      <div className="app-shell">
        <div className="app-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/quests" element={<QuestBoard />} />
          </Routes>
        </div>

        <nav className="bottom-nav">
          <NavLink to="/" end className={({ isActive }) => (isActive ? "nav-item active" : "nav-item")}>
            <span className="nav-icon">🧙</span>
            <span>Stats</span>
          </NavLink>
          <NavLink to="/quests" className={({ isActive }) => (isActive ? "nav-item active" : "nav-item")}>
            <span className="nav-icon">⚔️</span>
            <span>Quests</span>
          </NavLink>
        </nav>
      </div>
    </BrowserRouter>
  );
}

export default App;
