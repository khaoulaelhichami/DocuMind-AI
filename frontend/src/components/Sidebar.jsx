
import { NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  Upload,
  FileText,
  Settings,
  FolderOpen
} from "lucide-react";

function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="logo">
        <div className="logo-icon">D</div>
        <h2>Docu<span>Mind</span> AI</h2>
      </div>

      <p className="nav-label">MENU PRINCIPAL</p>

      <nav className="nav-menu">
        <NavLink to="/" end className={({ isActive }) =>
          isActive ? "nav-link active" : "nav-link"
        }>
          <LayoutDashboard size={19} />
          <span>Dashboard</span>
        </NavLink>

        <NavLink to="/upload" className={({ isActive }) =>
          isActive ? "nav-link active" : "nav-link"
        }>
          <Upload size={19} />
          <span>Importer un document</span>
        </NavLink>

        <NavLink to="/documents" className={({ isActive }) =>
          isActive ? "nav-link active" : "nav-link"
        }>
          <FolderOpen size={19} />
          <span>Mes documents</span>
        </NavLink>

        <NavLink to="/results" className={({ isActive }) =>
          isActive ? "nav-link active" : "nav-link"
        }>
          <FileText size={19} />
          <span>Résultats</span>
        </NavLink>
      </nav>

      <div className="sidebar-bottom">
        <Settings size={17} />
        <p>DocuMind AI © 2026</p>
        <small>Gestion intelligente des documents</small>
      </div>
    </aside>
  );
}

export default Sidebar;
