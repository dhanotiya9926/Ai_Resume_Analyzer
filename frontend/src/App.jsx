
// import { useEffect, useState } from "react";
// import API from "./services/api";
// import "./App.css";

// function App() {
//   const [isLogin, setIsLogin] = useState(true);
//   const [isLoggedIn, setIsLoggedIn] = useState(
//     !!sessionStorage.getItem("access_token")
//   );

//   const [name, setName] = useState("");
//   const [email, setEmail] = useState("");
//   const [password, setPassword] = useState("");

//   const [message, setMessage] = useState("");
//   const [loading, setLoading] = useState(false);

//   const [resume, setResume] = useState(null);
//   const [resumeId, setResumeId] = useState(null);

//   const [jobs, setJobs] = useState([]);
//   const [search, setSearch] = useState("");
//   const [selectedJob, setSelectedJob] = useState(null);

//   const [result, setResult] = useState(null);
//   const [history, setHistory] = useState([]);

//   const token = sessionStorage.getItem("access_token");

//   const authHeaders = {
//     Authorization: `Bearer ${token}`,
//   };

//   // LOGIN / REGISTER
//   const handleAuth = async (e) => {
//     e.preventDefault();
//     setMessage("");
//     setLoading(true);

//     try {
//       if (isLogin) {
//         const formData = new URLSearchParams();

//         formData.append("username", email);
//         formData.append("password", password);

//         const response = await API.post("/auth/login", formData, {
//           headers: {
//             "Content-Type": "application/x-www-form-urlencoded",
//           },
//         });

//         sessionStorage.setItem(
//           "access_token",
//           response.data.access_token
//         );

//         setIsLoggedIn(true);
//       } else {
//         const response = await API.post("/auth/register", {
//           name,
//           email,
//           password,
//         });

//         setMessage(
//           response.data.message ||
//             "Registration successful! Please login."
//         );

//         setIsLogin(true);
//         setPassword("");
//       }
//     } catch (error) {
//       setMessage(
//         error.response?.data?.detail ||
//           error.response?.data?.message ||
//           "Authentication failed."
//       );
//     } finally {
//       setLoading(false);
//     }
//   };

//   // LOGOUT
//   const handleLogout = () => {
//     sessionStorage.removeItem("access_token");

//     setIsLoggedIn(false);
//     setResumeId(null);
//     setSelectedJob(null);
//     setResult(null);
//     setHistory([]);
//     setJobs([]);
//     setMessage("");
//   };

//   // FETCH AVAILABLE JOBS
//   const fetchJobs = async () => {
//     try {
//       const response = await API.get("/job/available", {
//         headers: authHeaders,
//       });

//       setJobs(response.data);
//     } catch (error) {
//       setMessage(
//         error.response?.data?.detail ||
//           "Unable to load available jobs."
//       );
//     }
//   };

//   // FETCH ANALYSIS HISTORY
//   const fetchHistory = async () => {
//     try {
//       const response = await API.get("/matching/history", {
//         headers: authHeaders,
//       });

//       setHistory(response.data);
//     } catch (error) {
//       console.error("History Error:", error.response?.data);
//     }
//   };

//   useEffect(() => {
//     if (isLoggedIn) {
//       fetchJobs();
//       fetchHistory();
//     }
//   }, [isLoggedIn]);

//   // UPLOAD RESUME
//   const handleUpload = async (e) => {
//     e.preventDefault();

//     if (!resume) {
//       setMessage("Please select a PDF resume.");
//       return;
//     }

//     const formData = new FormData();
//     formData.append("file", resume);

//     try {
//       setLoading(true);
//       setMessage("Uploading resume...");

//       const response = await API.post(
//         "/resume/upload",
//         formData,
//         {
//           headers: authHeaders,
//         }
//       );

//       const uploadedResumeId =
//         response.data.resume_id || response.data.id;

//       if (uploadedResumeId) {
//         setResumeId(uploadedResumeId);
//         setMessage("Resume uploaded successfully!");
//       } else {
//         setMessage(
//           "Upload completed, but resume ID was not returned."
//         );
//       }
//     } catch (error) {
//       setMessage(
//         error.response?.data?.detail ||
//           "Resume upload failed."
//       );
//     } finally {
//       setLoading(false);
//     }
//   };

//   // ANALYZE RESUME AGAINST SELECTED JOB
//   const handleAnalyze = async () => {
//     if (!resumeId) {
//       setMessage("Please upload your resume first.");
//       return;
//     }

//     if (!selectedJob) {
//       setMessage("Please select a job first.");
//       return;
//     }

//     try {
//       setLoading(true);
//       setMessage("Analyzing resume with AI...");

//       const response = await API.post(
//         `/matching/analyze?resume_id=${resumeId}&job_id=${selectedJob.id}`,
//         {},
//         {
//           headers: authHeaders,
//         }
//       );

//       setResult(response.data);
//       setMessage("Resume analysis completed successfully!");

//       fetchHistory();
//     } catch (error) {
//       setMessage(
//         error.response?.data?.detail ||
//           "Resume analysis failed."
//       );
//     } finally {
//       setLoading(false);
//     }
//   };

//   // SEARCH JOBS
//   const filteredJobs = jobs.filter((job) => {
//     const searchText = search.toLowerCase();

//     return (
//       job.title?.toLowerCase().includes(searchText) ||
//       job.company?.toLowerCase().includes(searchText) ||
//       job.description?.toLowerCase().includes(searchText)
//     );
//   });

//   // LOGIN / REGISTER PAGE
//   if (!isLoggedIn) {
//     return (
//       <div className="auth-container">
//         <div className="auth-card">
//           <div className="logo">
//             <h1>
//               Resume<span>AI</span>
//             </h1>
//             <p>AI Resume Analyzer & Job Matcher</p>
//           </div>

//           <h2>
//             {isLogin ? "Welcome Back!" : "Create Account"}
//           </h2>

//           <p className="subtitle">
//             {isLogin
//               ? "Login to analyze your resume and discover jobs"
//               : "Create your ResumeAI account"}
//           </p>

//           <form onSubmit={handleAuth}>
//             {!isLogin && (
//               <div className="input-group">
//                 <label>Full Name</label>
//                 <input
//                   type="text"
//                   placeholder="Enter your full name"
//                   value={name}
//                   onChange={(e) => setName(e.target.value)}
//                   required
//                 />
//               </div>
//             )}

//             <div className="input-group">
//               <label>Email Address</label>
//               <input
//                 type="email"
//                 placeholder="Enter your email"
//                 value={email}
//                 onChange={(e) => setEmail(e.target.value)}
//                 required
//               />
//             </div>

//             <div className="input-group">
//               <label>Password</label>
//               <input
//                 type="password"
//                 placeholder="Enter your password"
//                 value={password}
//                 onChange={(e) => setPassword(e.target.value)}
//                 required
//               />
//             </div>

//             <button
//               type="submit"
//               className="auth-button"
//               disabled={loading}
//             >
//               {loading
//                 ? "Please wait..."
//                 : isLogin
//                 ? "Login"
//                 : "Register"}
//             </button>
//           </form>

//           {message && <p className="message">{message}</p>}

//           <p className="switch-text">
//             {isLogin
//               ? "Don't have an account?"
//               : "Already have an account?"}

//             <button
//               type="button"
//               onClick={() => {
//                 setIsLogin(!isLogin);
//                 setMessage("");
//               }}
//             >
//               {isLogin ? "Register" : "Login"}
//             </button>
//           </p>
//         </div>
//       </div>
//     );
//   }

//   // MAIN DASHBOARD
//   return (
//     <div className="dashboard">
//       <header className="navbar">
//         <h1>
//           Resume<span>AI</span>
//         </h1>

//         <div className="navbar-actions">
//           <span>AI Resume Analyzer</span>
//           <button onClick={handleLogout}>Logout</button>
//         </div>
//       </header>

//       <section className="welcome">
//         <h2>Welcome to your Dashboard 👋</h2>
//         <p>
//           Upload your resume, explore jobs and discover your
//           career opportunities.
//         </p>
//       </section>

//       {message && (
//         <div className="dashboard-message">
//           {message}
//         </div>
//       )}

//       {/* RESUME UPLOAD */}
//       <section className="dashboard-card">
//         <h3>📄 Upload Your Resume</h3>

//         <p>
//           Upload your PDF resume to get ATS score and job matching
//           insights.
//         </p>

//         <form onSubmit={handleUpload} className="upload-form">
//           <input
//             type="file"
//             accept=".pdf"
//             onChange={(e) => setResume(e.target.files[0])}
//             required
//           />

//           <button type="submit" disabled={loading}>
//             {loading ? "Uploading..." : "Upload Resume"}
//           </button>
//         </form>

//         {resumeId && (
//           <p className="success-text">
//             ✓ Resume uploaded and ready for analysis
//           </p>
//         )}
//       </section>

//       {/* AVAILABLE JOBS */}
//       <section className="jobs-section">
//         <div className="section-heading">
//           <div>
//             <h2>💼 Available Jobs</h2>
//             <p>Find jobs and check your resume compatibility.</p>
//           </div>

//           <button onClick={fetchJobs}>
//             Refresh Jobs
//           </button>
//         </div>

//         <input
//           className="search-input"
//           type="text"
//           placeholder="Search by job title, company or skills..."
//           value={search}
//           onChange={(e) => setSearch(e.target.value)}
//         />

//         <div className="jobs-grid">
//           {filteredJobs.length > 0 ? (
//             filteredJobs.map((job) => (
//               <div className="job-card" key={job.id}>
//                 <h3>{job.title}</h3>

//                 <p className="company-name">
//                   {job.company || "Company not specified"}
//                 </p>

//                 <p className="job-description">
//                   {job.description?.length > 160
//                     ? job.description.substring(0, 160) + "..."
//                     : job.description}
//                 </p>

//                 <div className="job-actions">
//                   <button
//                     className="secondary-button"
//                     onClick={() => setSelectedJob(job)}
//                   >
//                     View Details
//                   </button>

//                   <button
//                     onClick={() => {
//                       setSelectedJob(job);
//                       setResult(null);
//                       setMessage(
//                         "Job selected. Upload your resume and click Analyze."
//                       );
//                     }}
//                   >
//                     Select Job
//                   </button>
//                 </div>
//               </div>
//             ))
//           ) : (
//             <p className="empty-state">
//               No jobs found. Try another search.
//             </p>
//           )}
//         </div>
//       </section>

//       {/* SELECTED JOB DETAILS */}
//       {selectedJob && (
//         <section className="dashboard-card selected-job">
//           <div className="section-heading">
//             <h2>Selected Job</h2>

//             <button
//               className="secondary-button"
//               onClick={() => setSelectedJob(null)}
//             >
//               Clear Selection
//             </button>
//           </div>

//           <h3>{selectedJob.title}</h3>

//           <p className="company-name">
//             {selectedJob.company || "Company not specified"}
//           </p>

//           <p className="full-description">
//             {selectedJob.description}
//           </p>

//           <button
//             onClick={handleAnalyze}
//             disabled={loading || !resumeId}
//           >
//             {loading ? "Analyzing..." : "Analyze My Resume"}
//           </button>

//           {!resumeId && (
//             <p className="warning-text">
//               Upload your resume before starting analysis.
//             </p>
//           )}
//         </section>
//       )}

//       {/* ANALYSIS RESULTS */}
//       {result && (
//         <section className="results-section">
//           <h2>📊 Resume Analysis Results</h2>

//           <div className="score-grid">
//             <div className="score-card">
//               <p>ATS Score</p>
//               <h2>{result.ats_score}%</h2>
//             </div>

//             <div className="score-card">
//               <p>Job Match</p>
//               <h2>{result.matching_percentage}%</h2>
//             </div>
//           </div>

//           <div className="dashboard-card">
//             <h3>✅ Matched Skills</h3>

//             <div className="skill-list">
//               {result.matched_skills?.length > 0 ? (
//                 result.matched_skills.map((skill, index) => (
//                   <span className="skill-tag matched" key={index}>
//                     {skill}
//                   </span>
//                 ))
//               ) : (
//                 <p>No matched skills found.</p>
//               )}
//             </div>
//           </div>

//           <div className="dashboard-card">
//             <h3>⚠️ Missing Skills</h3>

//             <div className="skill-list">
//               {result.missing_skills?.length > 0 ? (
//                 result.missing_skills.map((skill, index) => (
//                   <span className="skill-tag missing" key={index}>
//                     {skill}
//                   </span>
//                 ))
//               ) : (
//                 <p>No missing skills identified.</p>
//               )}
//             </div>
//           </div>

//           <div className="dashboard-card">
//             <h3>💪 Strengths</h3>

//             <ul>
//               {result.strengths?.map((item, index) => (
//                 <li key={index}>{item}</li>
//               ))}
//             </ul>
//           </div>

//           <div className="dashboard-card">
//             <h3>📈 Areas to Improve</h3>

//             <ul>
//               {result.weaknesses?.map((item, index) => (
//                 <li key={index}>{item}</li>
//               ))}
//             </ul>
//           </div>

//           <div className="dashboard-card">
//             <h3>🤖 AI Suggestions</h3>

//             <ul>
//               {result.suggestions?.map((item, index) => (
//                 <li key={index}>{item}</li>
//               ))}
//             </ul>

//             <h3>Overall Feedback</h3>

//             <p>{result.overall_feedback}</p>
//           </div>
//         </section>
//       )}

//       {/* ANALYSIS HISTORY */}
//       <section className="history-section">
//         <div className="section-heading">
//           <div>
//             <h2>📚 Analysis History</h2>
//             <p>Your previous resume analysis records.</p>
//           </div>

//           <button onClick={fetchHistory}>
//             Refresh History
//           </button>
//         </div>

//         {history.length > 0 ? (
//           <div className="history-grid">
//             {history.map((item) => (
//               <div className="history-card" key={item.id}>
//                 <h3>Resume Analysis</h3>

//                 <p>
//                   ATS Score:{" "}
//                   <strong>{item.ats_score}%</strong>
//                 </p>

//                 <p>
//                   Match Percentage:{" "}
//                   <strong>{item.matching_percentage}%</strong>
//                 </p>

//                 <p>
//                   Date:{" "}
//                   {item.created_at
//                     ? new Date(item.created_at).toLocaleDateString()
//                     : "Not available"}
//                 </p>
//               </div>
//             ))}
//           </div>
//         ) : (
//           <p className="empty-state">
//             Your analysis history will appear here after your first analysis.
//           </p>
//         )}
//       </section>
//     </div>
//   );
// }

// export default App;


import { useEffect, useState } from "react";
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
  const [resumeId, setResumeId] = useState(null);

  const [jobs, setJobs] = useState([]);
  const [search, setSearch] = useState("");
  const [selectedJob, setSelectedJob] = useState(null);

  // CUSTOM JOB DESCRIPTION
  const [customJobTitle, setCustomJobTitle] = useState("");
  const [customCompany, setCustomCompany] = useState("");
  const [customJobDescription, setCustomJobDescription] = useState("");

  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);

  const token = sessionStorage.getItem("access_token");

  const authHeaders = {
    Authorization: `Bearer ${token}`,
  };

  // LOGIN / REGISTER
  const handleAuth = async (e) => {
    e.preventDefault();
    setMessage("");
    setLoading(true);

    try {
      if (isLogin) {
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
      } else {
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
          "Authentication failed."
      );
    } finally {
      setLoading(false);
    }
  };

  // LOGOUT
  const handleLogout = () => {
    sessionStorage.removeItem("access_token");

    setIsLoggedIn(false);
    setResumeId(null);
    setSelectedJob(null);
    setResult(null);
    setHistory([]);
    setJobs([]);
    setMessage("");
  };

  // FETCH AVAILABLE JOBS
  const fetchJobs = async () => {
    try {
      const response = await API.get("/job/available", {
        headers: authHeaders,
      });

      setJobs(response.data);
    } catch (error) {
      setMessage(
        error.response?.data?.detail ||
          "Unable to load available jobs."
      );
    }
  };

  // FETCH ANALYSIS HISTORY
  const fetchHistory = async () => {
    try {
      const response = await API.get("/matching/history", {
        headers: authHeaders,
      });

      setHistory(response.data);
    } catch (error) {
      console.error("History Error:", error.response?.data);
    }
  };

  useEffect(() => {
    if (isLoggedIn) {
      fetchJobs();
      fetchHistory();
    }
  }, [isLoggedIn]);

  // UPLOAD RESUME
  const handleUpload = async (e) => {
    e.preventDefault();

    if (!resume) {
      setMessage("Please select a PDF resume.");
      return;
    }

    const formData = new FormData();
    formData.append("file", resume);

    try {
      setLoading(true);
      setMessage("Uploading resume...");

      const response = await API.post(
        "/resume/upload",
        formData,
        {
          headers: authHeaders,
        }
      );

      const uploadedResumeId =
        response.data.resume_id || response.data.id;

      if (uploadedResumeId) {
        setResumeId(uploadedResumeId);
        setMessage("Resume uploaded successfully!");
      } else {
        setMessage(
          "Upload completed, but resume ID was not returned."
        );
      }
    } catch (error) {
      setMessage(
        error.response?.data?.detail ||
          "Resume upload failed."
      );
    } finally {
      setLoading(false);
    }
  };

  // ANALYZE RESUME AGAINST SELECTED JOB
  const handleAnalyze = async () => {
    if (!resumeId) {
      setMessage("Please upload your resume first.");
      return;
    }

    if (!selectedJob) {
      setMessage("Please select a job first.");
      return;
    }

    try {
      setLoading(true);
      setMessage("Analyzing resume with AI...");

      const response = await API.post(
        `/matching/analyze?resume_id=${resumeId}&job_id=${selectedJob.id}`,
        {},
        {
          headers: authHeaders,
        }
      );

      setResult(response.data);
      setMessage("Resume analysis completed successfully!");

      fetchHistory();
    } catch (error) {
      setMessage(
        error.response?.data?.detail ||
          "Resume analysis failed."
      );
    } finally {
      setLoading(false);
    }
  };

  // ANALYZE RESUME AGAINST CUSTOM JOB DESCRIPTION
  const handleCustomAnalyze = async (e) => {
    e.preventDefault();

    if (!resumeId) {
      setMessage("Please upload your resume first.");
      return;
    }

    if (
      !customJobTitle.trim() ||
      customJobDescription.trim().length < 50
    ) {
      setMessage(
        "Enter a job title and a job description of at least 50 characters."
      );
      return;
    }

    try {
      setLoading(true);
      setMessage(
        "Analyzing resume against your custom job description..."
      );
      setSelectedJob(null);

      const response = await API.post(
        "/matching/analyze-custom",
        {
          resume_id: Number(resumeId),
          job_title: customJobTitle.trim(),
          company: customCompany.trim() || null,
          job_description: customJobDescription.trim(),
        },
        {
          headers: {
            ...authHeaders,
            "Content-Type": "application/json",
          },
        }
      );

      setResult(response.data);
      setMessage("Custom job analysis completed successfully!");
    } catch (error) {
      setMessage(
        error.response?.data?.detail ||
          "Custom job analysis failed. Check that the backend endpoint is available."
      );
    } finally {
      setLoading(false);
    }
  };

  // SEARCH JOBS
  const filteredJobs = jobs.filter((job) => {
    const searchText = search.toLowerCase();

    return (
      job.title?.toLowerCase().includes(searchText) ||
      job.company?.toLowerCase().includes(searchText) ||
      job.description?.toLowerCase().includes(searchText)
    );
  });

  // LOGIN / REGISTER PAGE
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
              ? "Login to analyze your resume and discover jobs"
              : "Create your ResumeAI account"}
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

  // MAIN DASHBOARD
  return (
    <div className="dashboard">
      <header className="navbar">
        <h1>
          Resume<span>AI</span>
        </h1>

        <div className="navbar-actions">
          <span>AI Resume Analyzer</span>
          <button onClick={handleLogout}>Logout</button>
        </div>
      </header>

      <section className="welcome">
        <h2>Welcome to your Dashboard 👋</h2>
        <p>
          Upload your resume, explore jobs and discover your
          career opportunities.
        </p>
      </section>

      {message && (
        <div className="dashboard-message">
          {message}
        </div>
      )}

      {/* RESUME UPLOAD */}
      <section className="dashboard-card">
        <h3>📄 Upload Your Resume</h3>

        <p>
          Upload your PDF resume to get ATS score and job matching
          insights.
        </p>

        <form onSubmit={handleUpload} className="upload-form">
          <input
            type="file"
            accept=".pdf"
            onChange={(e) => setResume(e.target.files[0])}
            required
          />

          <button type="submit" disabled={loading}>
            {loading ? "Uploading..." : "Upload Resume"}
          </button>
        </form>

        {resumeId && (
          <p className="success-text">
            ✓ Resume uploaded and ready for analysis
          </p>
        )}
      </section>

      {/* AVAILABLE JOBS */}
      <section className="jobs-section">
        <div className="section-heading">
          <div>
            <h2>💼 Available Jobs</h2>
            <p>Find jobs and check your resume compatibility.</p>
          </div>

          <button onClick={fetchJobs}>
            Refresh Jobs
          </button>
        </div>

        <input
          className="search-input"
          type="text"
          placeholder="Search by job title, company or skills..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />

        <div className="jobs-grid">
          {filteredJobs.length > 0 ? (
            filteredJobs.map((job) => (
              <div className="job-card" key={job.id}>
                <h3>{job.title}</h3>

                <p className="company-name">
                  {job.company || "Company not specified"}
                </p>

                <p className="job-description">
                  {job.description?.length > 160
                    ? job.description.substring(0, 160) + "..."
                    : job.description}
                </p>

                <div className="job-actions">
                  <button
                    className="secondary-button"
                    onClick={() => setSelectedJob(job)}
                  >
                    View Details
                  </button>

                  <button
                    onClick={() => {
                      setSelectedJob(job);
                      setResult(null);
                      setMessage(
                        "Job selected. Upload your resume and click Analyze."
                      );
                    }}
                  >
                    Select Job
                  </button>
                </div>
              </div>
            ))
          ) : (
            <p className="empty-state">
              No jobs found. Try another search.
            </p>
          )}
        </div>
      </section>

      {/* CUSTOM JOB DESCRIPTION ANALYSIS */}
      <section className="dashboard-card custom-job-section">
        <h2>📝 Analyze Any Job Description</h2>

        <p>
          Paste a job description from any company, even if the job
          is not listed in Available Jobs.
        </p>

        <form
          onSubmit={handleCustomAnalyze}
          className="custom-job-form"
        >
          <div className="input-group">
            <label>Job Title</label>

            <input
              type="text"
              placeholder="e.g. Data Analyst"
              value={customJobTitle}
              onChange={(e) => setCustomJobTitle(e.target.value)}
              required
            />
          </div>

          <div className="input-group">
            <label>Company (Optional)</label>

            <input
              type="text"
              placeholder="e.g. Deloitte"
              value={customCompany}
              onChange={(e) => setCustomCompany(e.target.value)}
            />
          </div>

          <div className="input-group">
            <label>Job Description</label>

            <textarea
              rows="7"
              placeholder="Paste the complete job description here (minimum 50 characters)..."
              value={customJobDescription}
              onChange={(e) =>
                setCustomJobDescription(e.target.value)
              }
              minLength={50}
              required
            />
          </div>

          <button
            type="submit"
            disabled={loading || !resumeId}
          >
            {loading
              ? "Analyzing..."
              : "Analyze Custom Job"}
          </button>

          {!resumeId && (
            <p className="warning-text">
              Upload your resume first to analyze a custom job.
            </p>
          )}
        </form>
      </section>

      {/* SELECTED JOB DETAILS */}
      {selectedJob && (
        <section className="dashboard-card selected-job">
          <div className="section-heading">
            <h2>Selected Job</h2>

            <button
              className="secondary-button"
              onClick={() => setSelectedJob(null)}
            >
              Clear Selection
            </button>
          </div>

          <h3>{selectedJob.title}</h3>

          <p className="company-name">
            {selectedJob.company || "Company not specified"}
          </p>

          <p className="full-description">
            {selectedJob.description}
          </p>

          <button
            onClick={handleAnalyze}
            disabled={loading || !resumeId}
          >
            {loading
              ? "Analyzing..."
              : "Analyze My Resume"}
          </button>

          {!resumeId && (
            <p className="warning-text">
              Upload your resume before starting analysis.
            </p>
          )}
        </section>
      )}

      {/* ANALYSIS RESULTS */}
      {result && (
        <section className="results-section">
          <h2>📊 Resume Analysis Results</h2>

          <div className="score-grid">
            <div className="score-card">
              <p>ATS Score</p>
              <h2>{result.ats_score}%</h2>
            </div>

            <div className="score-card">
              <p>Job Match</p>
              <h2>{result.matching_percentage}%</h2>
            </div>
          </div>

          <div className="dashboard-card">
            <h3>✅ Matched Skills</h3>

            <div className="skill-list">
              {result.matched_skills?.length > 0 ? (
                result.matched_skills.map((skill, index) => (
                  <span
                    className="skill-tag matched"
                    key={index}
                  >
                    {skill}
                  </span>
                ))
              ) : (
                <p>No matched skills found.</p>
              )}
            </div>
          </div>

          <div className="dashboard-card">
            <h3>⚠️ Missing Skills</h3>

            <div className="skill-list">
              {result.missing_skills?.length > 0 ? (
                result.missing_skills.map((skill, index) => (
                  <span
                    className="skill-tag missing"
                    key={index}
                  >
                    {skill}
                  </span>
                ))
              ) : (
                <p>No missing skills identified.</p>
              )}
            </div>
          </div>

          <div className="dashboard-card">
            <h3>💪 Strengths</h3>

            <ul>
              {result.strengths?.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          </div>

          <div className="dashboard-card">
            <h3>📈 Areas to Improve</h3>

            <ul>
              {result.weaknesses?.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          </div>

          <div className="dashboard-card">
            <h3>🤖 AI Suggestions</h3>

            <ul>
              {result.suggestions?.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>

            <h3>Overall Feedback</h3>

            <p>{result.overall_feedback}</p>
          </div>
        </section>
      )}

      {/* ANALYSIS HISTORY */}
      <section className="history-section">
        <div className="section-heading">
          <div>
            <h2>📚 Analysis History</h2>
            <p>Your previous resume analysis records.</p>
          </div>

          <button onClick={fetchHistory}>
            Refresh History
          </button>
        </div>

        {history.length > 0 ? (
          <div className="history-grid">
            {history.map((item) => (
              <div className="history-card" key={item.id}>
                <h3>Resume Analysis</h3>

                <p>
                  ATS Score:{" "}
                  <strong>{item.ats_score}%</strong>
                </p>

                <p>
                  Match Percentage:{" "}
                  <strong>{item.matching_percentage}%</strong>
                </p>

                <p>
                  Date:{" "}
                  {item.created_at
                    ? new Date(
                        item.created_at
                      ).toLocaleDateString()
                    : "Not available"}
                </p>
              </div>
            ))}
          </div>
        ) : (
          <p className="empty-state">
            Your analysis history will appear here after your first
            analysis.
          </p>
        )}
      </section>
    </div>
  );
}

export default App;