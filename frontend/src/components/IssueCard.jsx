import React from "react";

export default function IssueCard({ issue, onSelect }) {
  return (
    <div className="issue-card" onClick={() => onSelect?.(issue)}>
      <div style={{ fontWeight: 600 }}>{issue.title}</div>
      <div className="pill" style={{ marginTop: 6 }}>
        {issue.issue_type} · {issue.priority}
      </div>
      {issue.assignee_detail && <div style={{ marginTop: 6 }}>Assignee: {issue.assignee_detail.username}</div>}
    </div>
  );
}
