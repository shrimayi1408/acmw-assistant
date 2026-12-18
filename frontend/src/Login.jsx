import { useState } from "react";
import { useNavigate } from "react-router-dom";

//pause on error message
//pause on conn.close() in signup for now
export default function Login() {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [email, setEmail] = useState("");
    const [department, setDepartment] = useState("");
    const [showSignupFields, setShowSignupFields] = useState(false);
    const [msg, setMsg] = useState("");
    const navigate = useNavigate();

    async function logIn() {
        const res = await fetch("http://localhost:8000/login", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ username, password }),
        });
        if (res.ok) {
            navigate("/home" , { state: { username } });
        } else {
            const data = await res.json();
            setMsg(data.detail);
        }
    }

    async function signUp() {
        // First click: just show the extra boxes
        if (!showSignupFields) {
            setShowSignupFields(true);
            setMsg("add email & dept, then click Sign up again");
            return;
        }
        // Second click: actually sign up
        if (!username || !password || !email || !department) {
            setMsg("All fields are required");
            return;
        }
        const res = await fetch("http://localhost:8000/signup", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ username, password, email, department }),
        });
        const data = await res.json();
        if (res.ok) {
            setShowSignupFields(false);
            setMsg("Account created! Now log in.");
        } else {
            setMsg(data.detail);
        }
    }

    return (
        <div style={{ maxWidth: 320, margin: "80px auto", display: "grid", gap: 10 }}>
            <h1>ACM-W Assistant</h1>
            <input placeholder="Username" value={username} onChange={e => setUsername(e.target.value)} />
            <input type="password" placeholder="Password" value={password} onChange={e => setPassword(e.target.value)} />
            {showSignupFields && ( <>
                <input type="email" placeholder="Email" value={email} onChange={e => setEmail(e.target.value)} />
                <input placeholder="Department" value={department} onChange={e => setDepartment(e.target.value)} />
                </>
            )}
            <button onClick={logIn}>Log in</button>
            <button onClick={signUp}>Sign up</button>
            {msg && <p>{msg}</p>}
        </div>
    );
    //function to check if the username and password are valid
    
}