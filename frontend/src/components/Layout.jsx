import React from "react";
import { Link } from "react-router-dom";
import { useAuth } from "../hooks/useAuth";

export default function Layout({ children }) {
  const { user, logout } = useAuth();
  return (
    <div className="app-shell">
      <aside className="sidebar">
        <h2>Tickets</h2>
        <nav>
          <div>
            <Link to="/projects">Projects</Link>
          </div>
        </nav>
        <div style={{ marginTop: "24px", fontSize: 14 }}>
          <div>{user?.username}</div>
          <button style={{ marginTop: 8 }} onClick={logout}>
            Logout
          </button>
        </div>
      </aside>
      <main className="content">{children}</main>
    </div>
  );
}
