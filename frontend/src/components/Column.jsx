import React from "react";
import IssueCard from "./IssueCard";

export default function Column({ column, issues, onSelect }) {
  return (
    <div className="column">
      <div style={{ fontWeight: 600, marginBottom: 8 }}>{column.name}</div>
      {issues.map((issue) => (
        <IssueCard key={issue.id} issue={issue} onSelect={onSelect} />
      ))}
    </div>
  );
}
