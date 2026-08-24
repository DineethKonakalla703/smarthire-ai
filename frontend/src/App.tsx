import { useState } from "react";
import axios from "axios";
import "./App.css";


const API_BASE_URL =
  "http://127.0.0.1:8001/api";


type Job = {
  id: number;
  title: string;
  description: string;
  required_skills: string[];
  preferred_skills: string[];
  minimum_experience: number | null;
};


type SkillMatch = {
  skill: string;
  requirement_type: string;
  match_status: string;
  matched_candidate_skill: string | null;
  similarity_score: number | null;
};


type ScoreBreakdown = {
  required_skill_score: number;
  preferred_skill_score: number;
  experience_score: number;
  education_score: number;
  semantic_score: number;
  project_relevance_score: number;
};


type ScreeningResult = {
  job_id: number;
  candidate_id: number;
  resume_id: number;
  screening_result_id: number;

  candidate_name: string | null;
  job_role: string | null;

  required_skill_matches: SkillMatch[];
  preferred_skill_matches: SkillMatch[];

  score_breakdown: ScoreBreakdown;

  final_score: number;

  recommendation: string;

  justification: string;
};


type RankingItem = {
  rank: number;

  screening_result_id: number;

  candidate_id: number;
  candidate_name: string | null;

  job_id: number;
  job_role: string;

  final_score: number;
  recommendation: string;
};


type RankingResponse = {
  job_id: number;
  candidates: RankingItem[];
};


function App() {
  const [jobDescription, setJobDescription] =
    useState("");

  const [job, setJob] =
    useState<Job | null>(null);

  const [selectedFile, setSelectedFile] =
    useState<File | null>(null);

  const [screeningResult, setScreeningResult] =
    useState<ScreeningResult | null>(null);

  const [rankings, setRankings] =
    useState<RankingItem[]>([]);

  const [jobLoading, setJobLoading] =
    useState(false);

  const [screeningLoading, setScreeningLoading] =
    useState(false);

  const [rankingsLoading, setRankingsLoading] =
    useState(false);

  const [error, setError] =
    useState<string | null>(null);


  const createJob = async () => {
    if (!jobDescription.trim()) {
      setError(
        "Please enter a job description."
      );

      return;
    }

    try {
      setError(null);
      setJobLoading(true);

      const response = await axios.post<Job>(
        `${API_BASE_URL}/jobs`,
        {
          description: jobDescription,
        }
      );

      setJob(response.data);

      setScreeningResult(null);
      setRankings([]);
      setSelectedFile(null);

    } catch (err) {
      console.error(err);

      setError(
        "Unable to create and analyze the job."
      );

    } finally {
      setJobLoading(false);
    }
  };


  const loadRankings = async (
    jobId: number
  ) => {
    try {
      setRankingsLoading(true);

      const response =
        await axios.get<RankingResponse>(
          `${API_BASE_URL}/screening/jobs/${jobId}/rankings`
        );

      setRankings(
        response.data.candidates
      );

    } catch (err) {
      console.error(err);

      setError(
        "Unable to load candidate rankings."
      );

    } finally {
      setRankingsLoading(false);
    }
  };


  const screenCandidate = async () => {
    if (!job) {
      setError(
        "Create a job before screening candidates."
      );

      return;
    }

    if (!selectedFile) {
      setError(
        "Please select a PDF resume."
      );

      return;
    }

    try {
      setError(null);
      setScreeningLoading(true);

      const formData = new FormData();

      formData.append(
        "file",
        selectedFile
      );

      formData.append(
        "semantic_threshold",
        "0.72"
      );

      const response =
        await axios.post<ScreeningResult>(
          `${API_BASE_URL}/screening/jobs/${job.id}/from-resume`,
          formData
        );

      setScreeningResult(
        response.data
      );

      await loadRankings(
        job.id
      );

      setSelectedFile(null);

      const fileInput =
        document.getElementById(
          "resume-file"
        ) as HTMLInputElement | null;

      if (fileInput) {
        fileInput.value = "";
      }

    } catch (err) {
      console.error(err);

      setError(
        "Unable to screen the candidate resume."
      );

    } finally {
      setScreeningLoading(false);
    }
  };


  const getRecommendationClass = (
    recommendation: string
  ) => {
    const value =
      recommendation.toUpperCase();

    if (value === "SHORTLIST") {
      return "shortlist";
    }

    if (value === "REVIEW") {
      return "review";
    }

    return "reject";
  };


  const getMatchClass = (
    status: string
  ) => {
    if (status === "EXACT_MATCH") {
      return "exact";
    }

    if (status === "SEMANTIC_MATCH") {
      return "semantic";
    }

    return "missing";
  };


  const renderSkillMatches = (
    matches: SkillMatch[]
  ) => {
    if (matches.length === 0) {
      return (
        <p className="empty-state">
          No skills in this category.
        </p>
      );
    }

    return (
      <div className="skill-match-list">
        {matches.map(
          (match, index) => (
            <div
              className="skill-match-row"
              key={`${match.skill}-${index}`}
            >
              <div>
                <strong>
                  {match.skill}
                </strong>

                {match.matched_candidate_skill &&
                  match.match_status !==
                    "MISSING" && (
                    <small>
                      Matched with{" "}
                      {
                        match
                          .matched_candidate_skill
                      }
                    </small>
                  )}
              </div>

              <span
                className={
                  "match-status " +
                  getMatchClass(
                    match.match_status
                  )
                }
              >
                {
                  match.match_status ===
                  "EXACT_MATCH"
                    ? "Exact"
                    : match.match_status ===
                        "SEMANTIC_MATCH"
                      ? "Semantic"
                      : "Missing"
                }
              </span>
            </div>
          )
        )}
      </div>
    );
  };


  return (
    <div className="app-shell">

      <aside className="sidebar">

        <div className="brand">
          <div className="brand-logo">
            S
          </div>

          <div>
            <h2>SmartHire</h2>
            <span>
              Candidate Intelligence
            </span>
          </div>
        </div>


        <nav className="sidebar-nav">

          <button className="nav-item active">
            <span>⌂</span>
            Screening
          </button>

          <button className="nav-item">
            <span>◎</span>
            Candidates
          </button>

          <button className="nav-item">
            <span>▣</span>
            Jobs
          </button>

          <button className="nav-item">
            <span>↗</span>
            Rankings
          </button>

        </nav>


        <div className="sidebar-footer">

          <div className="engine-card">

            <span className="online-dot" />

            <div>
              <strong>
                Screening Engine
              </strong>

              <small>
                Local AI mode
              </small>
            </div>

          </div>

        </div>

      </aside>


      <main className="main">

        <header className="page-header">

          <div>
            <p className="eyebrow">
              RECRUITMENT INTELLIGENCE
            </p>

            <h1>
              Candidate Screening
            </h1>

            <p className="page-subtitle">
              Analyze one job and rank
              multiple candidates using
              explainable AI.
            </p>
          </div>

          <div className="header-badge">
            Explainable AI
          </div>

        </header>


        {error && (
          <div className="error-banner">
            {error}

            <button
              onClick={() =>
                setError(null)
              }
            >
              ×
            </button>
          </div>
        )}


        <section className="workflow-grid">

          <article className="card">

            <div className="card-title-row">

              <div className="step">
                01
              </div>

              <div>
                <h2>
                  Create Job
                </h2>

                <p>
                  Paste the job description
                  once.
                </p>
              </div>

            </div>


            <textarea
              className="jd-input"
              value={jobDescription}
              disabled={job !== null}
              onChange={(event) =>
                setJobDescription(
                  event.target.value
                )
              }
              placeholder={
                "Paste the full job description here..."
              }
            />


            {!job ? (

              <button
                className="primary-btn full"
                disabled={jobLoading}
                onClick={createJob}
              >
                {jobLoading
                  ? "Analyzing job..."
                  : "Create & Analyze Job"}
              </button>

            ) : (

              <div className="job-created">

                <div>
                  <span>
                    Active Job
                  </span>

                  <strong>
                    {job.title}
                  </strong>
                </div>

                <div className="job-id">
                  ID #{job.id}
                </div>

              </div>
            )}


            {job && (

              <div className="job-summary">

                <div className="summary-row">
                  <span>
                    Minimum Experience
                  </span>

                  <strong>
                    {job.minimum_experience
                      ? `${job.minimum_experience}+ years`
                      : "Not specified"}
                  </strong>
                </div>


                <div className="skills-section">

                  <h4>
                    Required Skills
                  </h4>

                  <div className="chips">
                    {job.required_skills.map(
                      (skill) => (
                        <span
                          className="chip required"
                          key={skill}
                        >
                          {skill}
                        </span>
                      )
                    )}
                  </div>

                </div>


                <div className="skills-section">

                  <h4>
                    Preferred Skills
                  </h4>

                  <div className="chips">
                    {job.preferred_skills.map(
                      (skill) => (
                        <span
                          className="chip preferred"
                          key={skill}
                        >
                          {skill}
                        </span>
                      )
                    )}
                  </div>

                </div>


                <button
                  className="secondary-btn"
                  onClick={() => {
                    setJob(null);
                    setRankings([]);
                    setScreeningResult(
                      null
                    );
                  }}
                >
                  Start New Job
                </button>

              </div>
            )}

          </article>


          <article className="card">

            <div className="card-title-row">

              <div className="step">
                02
              </div>

              <div>
                <h2>
                  Screen Candidate
                </h2>

                <p>
                  Upload resumes against
                  the active job.
                </p>
              </div>

            </div>


            {!job ? (

              <div className="locked-panel">
                <div className="lock-icon">
                  🔒
                </div>

                <strong>
                  Create a job first
                </strong>

                <p>
                  Resume screening becomes
                  available after a job has
                  been created.
                </p>
              </div>

            ) : (

              <>
                <label className="upload-zone">

                  <input
                    id="resume-file"
                    type="file"
                    accept=".pdf,application/pdf"
                    onChange={(event) =>
                      setSelectedFile(
                        event.target
                          .files?.[0] ??
                          null
                      )
                    }
                  />

                  <div className="upload-symbol">
                    ↑
                  </div>

                  {selectedFile ? (
                    <>
                      <strong>
                        {selectedFile.name}
                      </strong>

                      <span>
                        {(
                          selectedFile.size /
                          1024
                        ).toFixed(1)}
                        {" KB"}
                      </span>
                    </>
                  ) : (
                    <>
                      <strong>
                        Choose Resume PDF
                      </strong>

                      <span>
                        PDF • Maximum 5 MB
                      </span>
                    </>
                  )}

                </label>


                <button
                  className="primary-btn full"
                  onClick={screenCandidate}
                  disabled={
                    screeningLoading ||
                    !selectedFile
                  }
                >
                  {screeningLoading
                    ? "Screening candidate..."
                    : "Screen Candidate"}
                </button>


                <p className="upload-help">
                  After screening, select
                  another PDF to rank another
                  candidate against the same job.
                </p>

              </>
            )}

          </article>

        </section>


        {screeningResult && (

          <section className="result-section">

            <div className="section-header">

              <div>
                <p className="eyebrow">
                  LATEST RESULT
                </p>

                <h2>
                  Candidate Intelligence
                </h2>
              </div>

            </div>


            <div className="result-layout">

              <article className="candidate-result-card">

                <div className="candidate-heading">

                  <div>
                    <span>
                      Candidate
                    </span>

                    <h2>
                      {
                        screeningResult
                          .candidate_name ||
                        "Unknown Candidate"
                      }
                    </h2>
                  </div>


                  <div
                    className={
                      "recommendation " +
                      getRecommendationClass(
                        screeningResult
                          .recommendation
                      )
                    }
                  >
                    {
                      screeningResult
                        .recommendation
                    }
                  </div>

                </div>


                <div className="score-hero">

                  <div className="score-circle">
                    <strong>
                      {
                        screeningResult
                          .final_score
                      }
                    </strong>

                    <span>
                      / 100
                    </span>
                  </div>

                  <div>
                    <span>
                      Overall Match
                    </span>

                    <h3>
                      {
                        screeningResult
                          .job_role
                      }
                    </h3>

                    <small>
                      Screening ID #
                      {
                        screeningResult
                          .screening_result_id
                      }
                    </small>
                  </div>

                </div>


                <div className="justification">

                  <h4>
                    Why this result?
                  </h4>

                  <p>
                    {
                      screeningResult
                        .justification
                    }
                  </p>

                </div>

              </article>


              <article className="score-card">

                <h3>
                  Score Breakdown
                </h3>

                {Object.entries(
                  screeningResult
                    .score_breakdown
                ).map(
                  ([key, value]) => (

                    <div
                      className="score-row"
                      key={key}
                    >

                      <div>
                        <span>
                          {
                            key
                              .replace(
                                /_/g,
                                " "
                              )
                              .replace(
                                /\b\w/g,
                                (letter) =>
                                  letter
                                    .toUpperCase()
                              )
                          }
                        </span>

                        <strong>
                          {value.toFixed(1)}%
                        </strong>
                      </div>

                      <div className="score-track">
                        <div
                          className="score-fill"
                          style={{
                            width: `${Math.min(
                              value,
                              100
                            )}%`,
                          }}
                        />
                      </div>

                    </div>
                  )
                )}

              </article>

            </div>


            <div className="matches-grid">

              <article className="card">

                <h3>
                  Required Skills
                </h3>

                {renderSkillMatches(
                  screeningResult
                    .required_skill_matches
                )}

              </article>


              <article className="card">

                <h3>
                  Preferred Skills
                </h3>

                {renderSkillMatches(
                  screeningResult
                    .preferred_skill_matches
                )}

              </article>

            </div>

          </section>
        )}


        {job && (

          <section className="rankings-section">

            <div className="section-header">

              <div>
                <p className="eyebrow">
                  LIVE RANKING
                </p>

                <h2>
                  Candidate Leaderboard
                </h2>
              </div>


              <button
                className="secondary-btn"
                disabled={rankingsLoading}
                onClick={() =>
                  loadRankings(job.id)
                }
              >
                {rankingsLoading
                  ? "Refreshing..."
                  : "Refresh Rankings"}
              </button>

            </div>


            {rankings.length === 0 ? (

              <div className="empty-ranking">
                No candidates have been
                screened for this job yet.
              </div>

            ) : (

              <div className="ranking-table-wrapper">

                <table className="ranking-table">

                  <thead>
                    <tr>
                      <th>Rank</th>
                      <th>Candidate</th>
                      <th>Score</th>
                      <th>
                        Recommendation
                      </th>
                    </tr>
                  </thead>


                  <tbody>

                    {rankings.map(
                      (candidate) => (

                        <tr
                          key={
                            candidate
                              .screening_result_id
                          }
                        >

                          <td>
                            <span className="rank-number">
                              #{candidate.rank}
                            </span>
                          </td>

                          <td>
                            <strong>
                              {
                                candidate
                                  .candidate_name ||
                                "Unknown Candidate"
                              }
                            </strong>
                          </td>

                          <td>
                            <strong className="ranking-score">
                              {
                                candidate
                                  .final_score
                              }
                              %
                            </strong>
                          </td>

                          <td>
                            <span
                              className={
                                "recommendation small " +
                                getRecommendationClass(
                                  candidate
                                    .recommendation
                                )
                              }
                            >
                              {
                                candidate
                                  .recommendation
                              }
                            </span>
                          </td>

                        </tr>
                      )
                    )}

                  </tbody>

                </table>

              </div>
            )}

          </section>
        )}

      </main>

    </div>
  );
}


export default App;