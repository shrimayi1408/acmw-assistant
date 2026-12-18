import { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";

export default function Home() {
    const location = useLocation();
    const username = location.state?.username; // get the username passed from the Login component
    const [members, setMembers] = useState([]);
    const [error, setError] = useState("");
    useEffect(() => {
        fetch("http://localhost:8000/users")
        .then(res => res.json())
        .then(data => setMembers(data))
        .catch(err => setError("Couldn't load members: " + err.message));
    }, []);

    const others = members.filter(m => m.username !== username); 

    return (
        <div style={{ maxWidth: 480, margin: "80px auto", textAlign: "center" }}>
            <h1>Welcome to the ACM-W Assistant{username ? `, ${username}` : ""}</h1>

            <h2 style={{ marginTop: 40 }}>ACM-W Members</h2>
            {error && <p>{error}</p>}
            {others.length === 0 && !error && <p>No other members yet.</p>}

            <div style={{ display: "grid", gap: 8, textAlign: "left" }}>
                {others.map(m => (
                <div key={m.username} style={{ padding: 12, border: "1px solid #ddd", borderRadius: 8 }}>
                    <strong>{m.username}</strong>
                    <div style={{ color: "#666" }}>{m.department}</div>
                    <a href={`mailto:${m.email}`} style={{ color: "#666", fontSize: 14 }}>{m.email}</a>
                </div>
                ))}
            </div>
        </div>
    );
}