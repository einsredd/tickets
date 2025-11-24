import React, { useEffect, useMemo, useState } from "react";
import { useParams } from "react-router-dom";
import Layout from "../components/Layout";
import Column from "../components/Column";
import { api } from "../api/client";

export default function BoardPage() {
  const { boardId } = useParams();
  const [board, setBoard] = useState(null);
  const [issues, setIssues] = useState([]);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [columnId, setColumnId] = useState(null);

  useEffect(() => {
    const load = async () => {
      const boardRes = await api.get(`/boards/${boardId}/`);
      setBoard(boardRes.data);
      if (boardRes.data.columns?.length) {
        setColumnId(boardRes.data.columns[0].id);
      }
      const issuesRes = await api.get(`/issues/?project=${boardRes.data.project}`);
      setIssues(issuesRes.data);
    };
    load();
  }, [boardId]);

  const issuesByColumn = useMemo(() => {
    const buckets = {};
    board?.columns?.forEach((c) => {
      buckets[c.id] = [];
    });
    issues.forEach((issue) => {
      const key = issue.column || columnId || (board?.columns?.[0]?.id ?? "none");
      buckets[key] = buckets[key] || [];
      buckets[key].push(issue);
    });
    return buckets;
  }, [issues, board, columnId]);

  const createIssue = async (e) => {
    e.preventDefault();
    const payload = {
      title,
      description,
      project: board.project,
      column: columnId,
    };
    const res = await api.post("/issues/", payload);
    setIssues((prev) => [...prev, res.data]);
    setTitle("");
    setDescription("");
  };

  if (!board) return <Layout>Loading board...</Layout>;

  return (
    <Layout>
      <div className="topbar">
        <div>
          <div className="pill">{board.name}</div>
          <h2>{board.description || "Team board"}</h2>
        </div>
      </div>

      <div className="card" style={{ marginBottom: 16 }}>
        <h3>Create issue</h3>
        <form className="form" onSubmit={createIssue}>
          <input placeholder="Title" value={title} onChange={(e) => setTitle(e.target.value)} required />
          <textarea
            placeholder="Description"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            rows={3}
          />
          <select value={columnId ?? ""} onChange={(e) => setColumnId(Number(e.target.value))}>
            {board.columns.map((c) => (
              <option key={c.id} value={c.id}>
                {c.name}
              </option>
            ))}
          </select>
          <button type="submit">Add</button>
        </form>
      </div>

      <div className="board-grid">
        {board.columns.map((column) => (
          <Column key={column.id} column={column} issues={issuesByColumn[column.id] || []} />
        ))}
      </div>
    </Layout>
  );
}
