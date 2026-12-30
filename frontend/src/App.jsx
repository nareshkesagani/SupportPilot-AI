
import { useState } from "react";
import "./App.css";
import { loginUser } from "./api/client";
import CustomerPortal from "./pages/CustomerPortal";

function App() {
  const [role, setRole] = useState("customer");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [loggedInUser, setLoggedInUser] = useState(() => {
    const savedUser = localStorage.getItem("supportpilot_user");
    return savedUser ? JSON.parse(savedUser) : null;
  });

  const handleLogin = async (event) => {
    event.preventDefault();

    setError("");
    setLoading(true);

    try {
      const response = await loginUser({
        email: email.trim(),
        password,
        role,
      });

      localStorage.setItem("supportpilot_token", response.access_token);
      localStorage.setItem(
        "supportpilot_user",
        JSON.stringify(response.user)
      );

      setLoggedInUser(response.user);
      setPassword("");
    } catch (err) {
      setError(err.message || "Unable to sign in. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("supportpilot_token");
    localStorage.removeItem("supportpilot_user");

    setLoggedInUser(null);
    setEmail("");
    setPassword("");
    setRole("customer");
    setError("");
  };

  // CUSTOMER PORTAL
  if (loggedInUser?.role === "customer") {
    return (
      <>
        <CustomerPortal />

        <button
          type="button"
          onClick={handleLogout}
          style={{
            position: "fixed",
            top: "20px",
            right: "6%",
            zIndex: 1000,
            padding: "10px 18px",
            border: "1px solid #e1e6ef",
            borderRadius: "10px",
            background: "#ffffff",
            color: "#34415a",
            fontWeight: 700,
            cursor: "pointer",
            boxShadow: "0 3px 12px rgba(30, 50, 90, 0.08)",
          }}
        >
          Sign out
        </button>
      </>
    );
  }

  // TEMPORARY STAFF WORKSPACE
  if (loggedInUser) {
    const dashboardName =
      loggedInUser.role === "support_team"
        ? "Support Team Console"
        : "Support Lead Console";

    return (
      <div className="app-container">
        <section className="login-card">
          <div className="brand-section">
            <div className="brand-icon">S</div>
            <h1>SupportPilot <span>AI</span></h1>
            <p>Your support, made smarter.</p>
          </div>

          <div className="welcome-section">
            <h2>Welcome, {loggedInUser.name}!</h2>
            <p>You have successfully signed in.</p>
          </div>

          <div className="form-group">
            <label>Your workspace</label>
            <h2>{dashboardName}</h2>
            <p>{loggedInUser.email}</p>
          </div>

          <button
            className="login-button"
            type="button"
            onClick={handleLogout}
          >
            Sign out
          </button>
        </section>
      </div>
    );
  }

  // LOGIN SCREEN
  return (
    <div className="app-container">
      <section className="login-card">
        <div className="brand-section">
          <div className="brand-icon">S</div>
          <h1>SupportPilot <span>AI</span></h1>
          <p>Your support, made smarter.</p>
        </div>

        <div className="welcome-section">
          <h2>Welcome back</h2>
          <p>Sign in to continue to your workspace.</p>
        </div>

        <form onSubmit={handleLogin}>
          <label className="field-label">I am signing in as</label>

          <div className="role-options">
            <button
              type="button"
              className={role === "customer" ? "role-option active" : "role-option"}
              onClick={() => setRole("customer")}
            >
              <span>👤</span>
              Customer
            </button>

            <button
              type="button"
              className={role === "support_team" ? "role-option active" : "role-option"}
              onClick={() => setRole("support_team")}
            >
              <span>🎧</span>
              Support Team
            </button>

            <button
              type="button"
              className={role === "support_lead" ? "role-option active" : "role-option"}
              onClick={() => setRole("support_lead")}
            >
              <span>🛡️</span>
              Support Lead
            </button>
          </div>

          <div className="form-group">
            <label htmlFor="email">Email address</label>
            <input
              id="email"
              type="email"
              placeholder="Enter your email"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="password">Password</label>
            <input
              id="password"
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              required
            />
          </div>

          {error && (
            <p role="alert" style={{ color: "#dc2626", marginBottom: "12px" }}>
              {error}
            </p>
          )}

          <button
            className="login-button"
            type="submit"
            disabled={loading}
          >
            {loading ? "Signing in..." : "Sign in"}
            {!loading && <span> →</span>}
          </button>
        </form>

        <p className="login-footer">
          Secure access to your customer support workspace.
        </p>
      </section>

      <section className="info-section">
        <div className="info-content">
          <span className="eyebrow">AI-POWERED CUSTOMER SUPPORT</span>
          <h2>Every conversation deserves a better answer.</h2>
          <p>
            SupportPilot AI helps support teams manage customer questions,
            find the right information, and prepare helpful responses with AI.
          </p>

          <div className="feature-list">
            <div><span>✓</span> Smarter ticket management</div>
            <div><span>✓</span> AI-assisted response drafts</div>
            <div><span>✓</span> Human approval before sending</div>
          </div>
        </div>

        <div className="info-decoration decoration-one"></div>
        <div className="info-decoration decoration-two"></div>
      </section>
    </div>
  );
}

export default App;
