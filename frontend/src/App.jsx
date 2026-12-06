
import { useState } from "react";
import API from "./services/api";
import "./App.css";

function App() {
  const [isLogin, setIsLogin] = useState(true);

  const [isLoggedIn, setIsLoggedIn] = useState(
    !!sessionStorage.getItem("access_token")
  );

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [resumeId, setResumeId] = useState(null);
  const [jobId, setJobId] = useState(null);
  const [result, setResult] = useState(null);

  // =========================
  // REGISTER AND LOGIN
  // =========================

  const handleAuth = async (e) => {
    e.preventDefault();

    setMessage("");
    setLoading(true);

    try {
      if (isLogin) {
        // OAuth2 login requires form data, not JSON
        const formData = new URLSearchParams();

        formData.append("username", email);
        formData.append("password", password);

        const response = await API.post("/auth/login", formData, {
          headers: {
            "Content-Type": "application/x-www-form-urlencoded",
          },
        });

        sessionStorage.setItem(
          "access_token",
          response.data.access_token
        );

        setIsLoggedIn(true);
        setMessage("");
      } else {
        // Registration accepts JSON
        const response = await API.post("/auth/register", {
          name,
          email,
          password,
        });

        setMessage(
          response.data.message ||
            "Registration successful! Please login."
        );

        setIsLogin(true);
        setPassword("");
      }
    } catch (error) {
      setMessage(
        error.response?.data?.detail ||
          error.response?.data?.message ||
          "Authentication failed. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  // =========================
  // LOGOUT
  // =========================

  const handleLogout = () => {
    sessionStorage.removeItem("access_token");

    setIsLoggedIn(false);
    setMessage("Logged out successfully");
    setResult(null);
  };

  // =========================
  // RESUME UPLOAD
  // =========================

  const handleUpload = async (e) => {
    e.preventDefault();

    if (!resume) {
      setMessage("Please select a PDF resume.");
      return;
    }

    const formData = new FormData();

    formData.append("file", resume);

    try {
      setMessage("Uploading resume...");

      const token = sessionStorage.getItem("access_token");

      const response = await API.post("/resume/upload", formData, {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      // Adjust this according to your resume upload response schema
      const uploadedResumeId =
        response.data.resume_id || response.data.id;

      if (uploadedResumeId) {
        setResumeId(uploadedResumeId);
      }

      setMessage("Resume uploaded successfully!");

      console.log("Resume Upload Response:", response.data);
    } catch (error) {
      setMessage(
        error.response?.data?.detail ||
          "Resume upload failed. Please check the backend API."
      );

      console.error("Upload Error:", error.response?.data);
    }
  };

  // =========================
  // JOB MATCHING
  // =========================

  const handleAnalyze = async () => {
    if (!resumeId) {
      setMessage("Please upload your resume first.");
      return;
    }

    if (!jobId) {
      setMessage(
        "Please create a job through the Jobs API and enter its ID."
      );
      return;
    }

    try {
      setMessage("Analyzing resume...");

      const token = sessionStorage.getItem("access_token");

      const response = await API.post(
        `/matching/analyze?resume_id=${resumeId}&job_id=${jobId}`,
        {},
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      setResult(response.data);

      setMessage("Resume analysis completed successfully!");
    } catch (error) {
      setMessage(
        error.response?.data?.detail ||
          "Resume analysis failed."
      );

      console.error("Matching Error:", error.response?.data);
    }
  };

  // =========================
  // LOGIN / REGISTER PAGE
  // =========================

  if (!isLoggedIn) {
    return (
      <div className="auth-container">
        <div className="auth-card">
          <div className="logo">
            <h1>
              Resume<span>AI</span>
            </h1>

            <p>AI Resume Analyzer & Job Matcher</p>
          </div>

          <h2>
            {isLogin ? "Welcome Back!" : "Create Account"}
          </h2>

          <p className="subtitle">
            {isLogin
              ? "Login to analyze your resume and find jobs"
              : "Register to get started with ResumeAI"}
          </p>

          <form onSubmit={handleAuth}>
            {!isLogin && (
              <div className="input-group">
                <label>Full Name</label>

                <input
                  type="text"
                  placeholder="Enter your full name"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  required
                />
              </div>
            )}

            <div className="input-group">
              <label>Email Address</label>

              <input
                type="email"
                placeholder="Enter your email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>

            <div className="input-group">
              <label>Password</label>

              <input
                type="password"
                placeholder="Enter your password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
            </div>

            <button
              type="submit"
              className="auth-button"
              disabled={loading}
            >
              {loading
                ? "Please wait..."
                : isLogin
                ? "Login"
                : "Register"}
            </button>
          </form>

          {message && <p className="message">{message}</p>}

          <p className="switch-text">
            {isLogin
              ? "Don't have an account?"
              : "Already have an account?"}

            <button
              type="button"
              onClick={() => {
                setIsLogin(!isLogin);
                setMessage("");
              }}
            >
              {isLogin ? "Register" : "Login"}
            </button>
          </p>
        </div>
      </div>
    );
  }

  // =========================
  // DASHBOARD
  // =========================

  return (
    <div className="dashboard">
      <header className="navbar">
        <h1>
          Resume<span>AI</span>
        </h1>

        <button onClick={handleLogout}>Logout</button>
      </header>

      <section className="welcome">
        <h2>Welcome to your Dashboard 👋</h2>

        <p>
          Analyze your resume and discover the right job opportunities.
        </p>
      </section>

      <div className="dashboard-cards">
        {/* RESUME UPLOAD */}

        <div className="dashboard-card">
          <h3>📄 Resume Upload</h3>

          <p>Upload your PDF resume for AI analysis.</p>

          <form onSubmit={handleUpload}>
            <input
              type="file"
              accept=".pdf"
              onChange={(e) => setResume(e.target.files[0])}
              required
            />

            <button type="submit">Upload Resume</button>
          </form>
        </div>

        {/* JOB DESCRIPTION */}

        <div className="dashboard-card">
          <h3>💼 Job Matching</h3>

          <p>
            Enter the Job ID of a job already created through your Jobs API.
          </p>

          <input
            type="number"
            placeholder="Enter Job ID"
            value={jobId || ""}
            onChange={(e) =>
              setJobId(e.target.value ? Number(e.target.value) : null)
            }
          />

          <textarea
            placeholder="Job description (for reference)"
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
          />

          <button onClick={handleAnalyze}>
            Analyze & Match
          </button>
        </div>

        {/* ATS SCORE */}

        <div className="dashboard-card">
          <h3>📊 ATS Score</h3>

          <p>Your resume ATS score will appear here.</p>

          {result ? (
            <h2>{result.ats_score}%</h2>
          ) : (
            <h2>--%</h2>
          )}
        </div>

        {/* ANALYSIS RESULT */}

        <div className="dashboard-card">
          <h3>📚 Analysis Result</h3>

          {result ? (
            <>
              <p>
                Matching Percentage:{" "}
                {result.matching_percentage}%
              </p>

              <p>
                ATS Score: {result.ats_score}
              </p>

              <p>
                Matched Skills:{" "}
                {result.matched_skills?.join(", ") || "None"}
              </p>

              <p>
                Missing Skills:{" "}
                {result.missing_skills?.join(", ") || "None"}
              </p>

              <p>
                Feedback: {result.overall_feedback}
              </p>
            </>
          ) : (
            <p>Analysis results will appear here.</p>
          )}
        </div>
      </div>

      {message && (
        <p className="dashboard-message">{message}</p>
      )}
    </div>
  );
}

export default App;
