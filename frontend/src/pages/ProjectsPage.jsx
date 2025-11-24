import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import Layout from "../components/Layout";
import { api } from "../api/client";

export default function ProjectsPage() {
  const [projects, setProjects] = useState([]);
  const [name, setName] = useState("");
  const [key, setKey] = useState("");
  const [description, setDescription] = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    api.get("/projects/").then((res) => setProjects(res.data));
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    const res = await api.post("/projects/", { name, key, description });
    setProjects((prev) => [...prev, res.data]);
    setName("");
    setKey("");
    setDescription("");
  };

  return (
    <Layout>
      <div className="topbar">
        <h2>Projects</h2>
        <button onClick={() => navigate("/login")}>Switch account</button>
      </div>
      <div style={{ display: "grid", gap: 16, gridTemplateColumns: "1fr 1fr" }}>
        <div className="card">
          <h3>Create project</h3>
          <form className="form" onSubmit={handleCreate}>
            <input placeholder="Name" value={name} onChange={(e) => setName(e.target.value)} required />
            <input placeholder="Key" value={key} onChange={(e) => setKey(e.target.value)} required />
            <textarea
              placeholder="Description"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              rows={3}
            />
            <button type="submit">Create</button>
          </form>
        </div>
        <div className="card">
          <h3>Existing</h3>
          {projects.map((p) => (
            <div
              key={p.id}
              style={{ padding: "10px 0", borderBottom: "1px solid #e2e8f0", cursor: "pointer" }}
              onClick={() => navigate(`/boards/${p.default_board_id || ""}`)}
            >
              <div style={{ fontWeight: 600 }}>
                {p.name} ({p.key})
              </div>
              <div style={{ color: "#475569" }}>{p.description}</div>
            </div>
          ))}
          {!projects.length && <div>No projects yet</div>}
        </div>
      </div>
    </Layout>
  );
}
