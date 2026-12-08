
import { Bell, Search } from "lucide-react";

function Topbar() {
  return (
    <header className="topbar">
      <div className="topbar-title">
        Intelligent Document Management
      </div>

      <div className="user-profile">
        <button className="icon-button" aria-label="Notifications">
          <Bell size={19} />
        </button>

        <div className="user-avatar">U</div>

        <div className="user-info">
          <strong>Utilisateur</strong>
          <small>Administrateur</small>
        </div>
      </div>
    </header>
  );
}

export default Topbar;
