
import { useEffect, useState } from "react";
import {
  getTickets,
  createTicket,
} from "../api/client";
import "../styles/CustomerPortal.css";

function CustomerPortal() {
  const user = JSON.parse(
    localStorage.getItem("supportpilot_user") || "{}"
  );

  const [tickets, setTickets] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const [subject, setSubject] = useState("");
  const [description, setDescription] = useState("");
  const [orderId, setOrderId] = useState("");
  const [submitting, setSubmitting] = useState(false);

  const loadTickets = async () => {
    try {
      setError("");
      const response = await getTickets();
      setTickets(response.tickets || []);
    } catch (err) {
      setError(err.message || "Unable to load tickets.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTickets();
  }, []);

  const handleCreateTicket = async (event) => {
    event.preventDefault();
    setError("");
    setSuccess("");
    setSubmitting(true);

    try {
      const response = await createTicket({
        subject: subject.trim(),
        description: description.trim(),
        order_id: orderId.trim() || null,
      });

      setSuccess(
        response.message || "Your support ticket was created successfully."
      );

      setSubject("");
      setDescription("");
      setOrderId("");

      await loadTickets();
    } catch (err) {
      setError(err.message || "Unable to create ticket.");
    } finally {
      setSubmitting(false);
    }
  };

  const openCount = tickets.filter(
    (ticket) => ticket.status === "Open"
  ).length;

  const progressCount = tickets.filter(
    (ticket) => ticket.status === "In Progress"
  ).length;

  const resolvedCount = tickets.filter(
    (ticket) => ticket.status === "Resolved"
  ).length;

  return (
    <div className="customer-portal">
      <header className="portal-header">
        <div>
          <p className="portal-eyebrow">CUSTOMER WORKSPACE</p>
          <h1>Welcome back, {user.name || "Customer"}!</h1>
          <p>How can we help you today?</p>
        </div>

        <div className="customer-avatar">
          {(user.name || "C").charAt(0).toUpperCase()}
        </div>
      </header>

      <section className="ticket-stats">
        <div className="ticket-stat-card">
          <span>Total tickets</span>
          <strong>{tickets.length}</strong>
        </div>

        <div className="ticket-stat-card">
          <span>Open</span>
          <strong>{openCount}</strong>
        </div>

        <div className="ticket-stat-card">
          <span>In progress</span>
          <strong>{progressCount}</strong>
        </div>

        <div className="ticket-stat-card">
          <span>Resolved</span>
          <strong>{resolvedCount}</strong>
        </div>
      </section>

      <div className="portal-content">
        <section className="portal-panel">
          <div className="panel-heading">
            <div>
              <h2>Create a support ticket</h2>
              <p>Tell us what you need help with.</p>
            </div>
            <span className="panel-icon">＋</span>
          </div>

          <form onSubmit={handleCreateTicket}>
            <label htmlFor="subject">Subject</label>
            <input
              id="subject"
              value={subject}
              onChange={(event) => setSubject(event.target.value)}
              placeholder="Briefly describe your issue"
              maxLength={200}
              required
            />

            <label htmlFor="orderId">Order reference (optional)</label>
            <input
              id="orderId"
              value={orderId}
              onChange={(event) => setOrderId(event.target.value)}
              placeholder="Example: O-701"
            />

            <label htmlFor="description">How can we help?</label>
            <textarea
              id="description"
              value={description}
              onChange={(event) => setDescription(event.target.value)}
              placeholder="Describe your issue in detail..."
              rows={5}
              required
            />

            {error && <p className="portal-error" role="alert">{error}</p>}
            {success && <p className="portal-success" role="status">{success}</p>}

            <button
              className="portal-submit-button"
              type="submit"
              disabled={submitting}
            >
              {submitting ? "Submitting..." : "Submit ticket →"}
            </button>
          </form>
        </section>

        <section className="portal-panel tickets-panel">
          <div className="panel-heading">
            <div>
              <h2>My support tickets</h2>
              <p>Track your requests and their progress.</p>
            </div>
            <span className="ticket-count">{tickets.length} tickets</span>
          </div>

          {loading ? (
            <p className="portal-muted">Loading your tickets...</p>
          ) : error && tickets.length === 0 ? (
            <p className="portal-error">{error}</p>
          ) : tickets.length === 0 ? (
            <div className="empty-tickets">
              <span>📩</span>
              <h3>No tickets yet</h3>
              <p>Your support requests will appear here.</p>
            </div>
          ) : (
            <div className="ticket-list">
              {tickets.map((ticket) => (
                <article className="ticket-item" key={ticket.id}>
                  <div className="ticket-item-top">
                    <span className="ticket-id">
                      #{ticket.id}
                    </span>
                    <span
                      className={`ticket-status ${ticket.status
                        ?.toLowerCase()
                        .replace(/\s+/g, "-")}`}
                    >
                      {ticket.status}
                    </span>
                  </div>

                  <h3>{ticket.subject}</h3>
                  <p>{ticket.description}</p>
                  <span className="ticket-date">
                    {ticket.created_at
                      ? new Date(ticket.created_at).toLocaleDateString()
                      : ""}
                  </span>
                </article>
              ))}
            </div>
          )}
        </section>
      </div>

      <footer className="portal-footer">
        SupportPilot AI · Your support, made smarter.
      </footer>
    </div>
  );
}

export default CustomerPortal;
