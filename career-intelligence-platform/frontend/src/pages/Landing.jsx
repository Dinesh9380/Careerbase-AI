import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import api from '../services/api';
import {
  Sparkles, ArrowRight, CheckCircle2, ShieldCheck, Database,
  Brain, FileText, Map, Award, Lock, TrendingUp,
  Briefcase, MapPin, IndianRupee, ExternalLink
} from 'lucide-react';
import Badge from '../components/Badge';

const Landing = () => {
  const [featuredJobs, setFeaturedJobs] = useState([]);

  useEffect(() => {
    api.get('/jobs/public')
      .then(res => setFeaturedJobs(res.data || []))
      .catch(() => {});
  }, []);

  return (
    <div className="flex flex-col min-h-screen">

      {/* Hero Section (Original EduCareer AI Style) */}
      <section className="relative overflow-hidden pt-12 pb-20 lg:pt-20 lg:pb-28">
        <div className="absolute top-1/4 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[350px] bg-primary-500/15 dark:bg-primary-500/10 blur-[100px] rounded-full pointer-events-none -z-10" />

        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">

          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-primary-50 dark:bg-primary-950/60 border border-primary-200/70 dark:border-primary-800/60 text-primary-700 dark:text-primary-300 text-xs font-semibold mb-6 shadow-sm">
            <Award className="w-4 h-4 text-primary-600" />
            <span>AI Career Guidance · Advancing Quality Education & Employability in India</span>
          </div>

          <h1 className="text-4xl sm:text-6xl lg:text-7xl font-extrabold tracking-tight text-slate-900 dark:text-white leading-[1.1] max-w-4xl mx-auto">
            Discover Your Skills. <br />
            <span className="bg-gradient-to-r from-primary-600 via-teal-600 to-emerald-500 bg-clip-text text-transparent">
              Find Your Career.
            </span> <br />
            Build Your Future.
          </h1>

          <p className="mt-6 text-base sm:text-lg text-slate-600 dark:text-slate-300 max-w-2xl mx-auto leading-relaxed">
            India's AI-driven student career intelligence platform combining adaptive skill assessments,
            explainable career recommendations in ₹ LPA, skill-matched job preferences with direct official company applications,
            personalized learning roadmaps, and blockchain-verified credentials.
          </p>

          {/* Call to Actions */}
          <div className="mt-8 flex flex-col sm:flex-row items-center justify-center gap-3">
            <Link
              to="/register"
              className="w-full sm:w-auto px-6 py-3 rounded-xl bg-primary-600 hover:bg-primary-500 text-white font-bold text-sm shadow-lg shadow-primary-500/25 transition-all flex items-center justify-center gap-2"
            >
              Start Free Assessment <ArrowRight className="w-4 h-4" />
            </Link>
            <Link
              to="/login"
              className="w-full sm:w-auto px-5 py-3 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-200 font-semibold text-sm hover:bg-slate-50 dark:hover:bg-slate-800 transition-all flex items-center justify-center gap-2"
            >
              Sign In to Portal
            </Link>
            <Link
              to="/verify"
              className="w-full sm:w-auto px-5 py-3 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-200 font-semibold text-sm hover:bg-slate-50 dark:hover:bg-slate-800 transition-all flex items-center justify-center gap-2"
            >
              <ShieldCheck className="w-4 h-4 text-emerald-600" /> Verify Blockchain Credential
            </Link>
          </div>

        </div>
      </section>

      {/* Metrics Banner */}
      <section className="border-y border-slate-200/80 dark:border-slate-800/80 bg-white/40 dark:bg-slate-900/40 backdrop-blur-sm py-8">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6 text-center">
            <div>
              <div className="text-3xl font-extrabold text-primary-600 dark:text-primary-400">20+</div>
              <div className="text-xs font-medium text-slate-500 mt-1">Target Career Roles</div>
            </div>
            <div>
              <div className="text-3xl font-extrabold text-indigo-600 dark:text-indigo-400">100+</div>
              <div className="text-xs font-medium text-slate-500 mt-1">Categorized Skills</div>
            </div>
            <div>
              <div className="text-3xl font-extrabold text-emerald-600 dark:text-emerald-400">₹6–40 LPA</div>
              <div className="text-xs font-medium text-slate-500 mt-1">Indian Market Salary Bands</div>
            </div>
            <div>
              <div className="text-3xl font-extrabold text-blue-600 dark:text-blue-400">100%</div>
              <div className="text-xs font-medium text-slate-500 mt-1">On-Chain & Official Apply</div>
            </div>
          </div>
        </div>
      </section>

      {/* Live Indian Tech Openings (Skill-Matched & Direct Official Website Redirect) */}
      {featuredJobs.length > 0 && (
        <section id="jobs" className="py-16 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 w-full">
          <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-10">
            <div>
              <h2 className="text-xs font-extrabold uppercase tracking-widest text-primary-600 dark:text-primary-400">
                Real-World Career Opportunities
              </h2>
              <h3 className="text-2xl sm:text-3xl font-extrabold text-slate-900 dark:text-white mt-1">
                Live Indian Tech Openings (₹ LPA)
              </h3>
              <p className="text-xs sm:text-sm text-slate-600 dark:text-slate-400 mt-1">
                Match roles directly against your assessed skills, or click Apply to open the company's official career portal.
              </p>
            </div>
            <Link
              to="/login"
              className="px-4 py-2.5 rounded-xl bg-primary-600 hover:bg-primary-500 text-white text-xs font-bold shadow-md shadow-primary-500/20 inline-flex items-center gap-1.5 self-start sm:self-auto"
            >
              Match With My Skills <ArrowRight className="w-3.5 h-3.5" />
            </Link>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {featuredJobs.map((job) => (
              <div key={job.id} className="glass-card p-6 flex flex-col justify-between hover:border-primary-500/40 transition-all">
                <div>
                  <div className="flex items-start justify-between gap-2">
                    <div className="flex items-center gap-3">
                      <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-primary-600 to-emerald-600 text-white flex items-center justify-center font-bold text-sm shadow-sm">
                        {job.company_short}
                      </div>
                      <div>
                        <h4 className="font-bold text-sm text-slate-900 dark:text-white">{job.title}</h4>
                        <p className="text-xs text-slate-500">{job.company}</p>
                      </div>
                    </div>
                    <Badge variant="primary" className="text-[10px]">{job.work_mode}</Badge>
                  </div>

                  <div className="mt-4 flex flex-wrap items-center gap-3 text-xs">
                    <span className="font-extrabold text-emerald-600 dark:text-emerald-400 flex items-center gap-0.5">
                      <IndianRupee className="w-3.5 h-3.5" /> {job.salary_inr.replace('₹', '')}
                    </span>
                    <span className="text-slate-500 flex items-center gap-1">
                      <MapPin className="w-3.5 h-3.5" /> {job.location}
                    </span>
                  </div>

                  <div className="mt-3 flex flex-wrap gap-1.5">
                    {job.required_skills?.slice(0, 4).map((s, idx) => (
                      <span key={idx} className="px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800 text-[10px] font-medium text-slate-700 dark:text-slate-300">
                        {s.name}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="mt-5 pt-3 border-t border-slate-100 dark:border-slate-800 flex items-center justify-between">
                  <span className="text-[11px] text-slate-400">{job.experience}</span>
                  <a
                    href={job.apply_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="px-3.5 py-1.5 rounded-lg bg-primary-600 hover:bg-primary-500 text-white font-bold text-xs inline-flex items-center gap-1.5 shadow-sm"
                  >
                    Apply Official <ExternalLink className="w-3 h-3" />
                  </a>
                </div>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* 8 Core Innovations Grid (Original EduCareer AI Layout) */}
      <section id="features" className="py-20 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 border-t border-slate-200/80 dark:border-slate-800/80">
        <div className="text-center max-w-3xl mx-auto mb-16">
          <h2 className="text-xs font-extrabold uppercase tracking-widest text-primary-600 dark:text-primary-400">
            Integrated Architecture
          </h2>
          <h3 className="text-3xl sm:text-4xl font-extrabold text-slate-900 dark:text-white mt-2">
            Eight Pillars of Student Career Intelligence
          </h3>
          <p className="text-sm text-slate-600 dark:text-slate-400 mt-3">
            Every feature is production-ready, tailored for Indian learners & tech hiring, and built to eliminate guesswork from career planning.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">

          <div className="glass-card p-6 flex flex-col justify-between">
            <div>
              <div className="w-10 h-10 rounded-xl bg-blue-50 dark:bg-blue-950 text-blue-600 flex items-center justify-center mb-4">
                <Brain className="w-5 h-5" />
              </div>
              <h4 className="font-bold text-base text-slate-900 dark:text-white mb-2">1. AI/ML Career Engine</h4>
              <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
                ML career classifier combined with transparent rule-matching explaining precisely WHY each role and ₹ LPA band fits you.
              </p>
            </div>
            <div className="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800 text-[11px] text-blue-600 font-semibold">
              Explainable AI Decisions
            </div>
          </div>

          <div className="glass-card p-6 flex flex-col justify-between">
            <div>
              <div className="w-10 h-10 rounded-xl bg-indigo-50 dark:bg-indigo-950 text-indigo-600 flex items-center justify-center mb-4">
                <CheckCircle2 className="w-5 h-5" />
              </div>
              <h4 className="font-bold text-base text-slate-900 dark:text-white mb-2">2. Adaptive Testing</h4>
              <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
                Dynamic skill evaluations across 16 domains. Questions adapt difficulty in real-time based on your consecutive responses.
              </p>
            </div>
            <div className="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800 text-[11px] text-indigo-600 font-semibold">
              Real-Time Dynamic Scoring
            </div>
          </div>

          <div className="glass-card p-6 flex flex-col justify-between">
            <div>
              <div className="w-10 h-10 rounded-xl bg-emerald-50 dark:bg-emerald-950 text-emerald-600 flex items-center justify-center mb-4">
                <ShieldCheck className="w-5 h-5" />
              </div>
              <h4 className="font-bold text-base text-slate-900 dark:text-white mb-2">3. Blockchain Registry</h4>
              <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
                Cryptographic SHA-256 Merkle ledger providing tamper-evident certificate verification without exposing sensitive student PII.
              </p>
            </div>
            <div className="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800 text-[11px] text-emerald-600 font-semibold">
              Public Proof & Hash Check
            </div>
          </div>

          <div className="glass-card p-6 flex flex-col justify-between">
            <div>
              <div className="w-10 h-10 rounded-xl bg-amber-50 dark:bg-amber-950 text-amber-600 flex items-center justify-center mb-4">
                <FileText className="w-5 h-5" />
              </div>
              <h4 className="font-bold text-base text-slate-900 dark:text-white mb-2">4. Resume Vision AI</h4>
              <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
                Upload PDF or scanned resumes. Extraction identifies skills, computes ATS coverage, and syncs directly into your profile.
              </p>
            </div>
            <div className="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800 text-[11px] text-amber-600 font-semibold">
              1-Click Profile Sync
            </div>
          </div>

          <div className="glass-card p-6 flex flex-col justify-between">
            <div>
              <div className="w-10 h-10 rounded-xl bg-purple-50 dark:bg-purple-950 text-purple-600 flex items-center justify-center mb-4">
                <Map className="w-5 h-5" />
              </div>
              <h4 className="font-bold text-base text-slate-900 dark:text-white mb-2">5. 5-Tier Roadmaps</h4>
              <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
                Progressive milestones from Foundation to Professional, linked to curated learning resources, mini-projects, and progress tracking.
              </p>
            </div>
            <div className="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800 text-[11px] text-purple-600 font-semibold">
              Actionable Gap Bridging
            </div>
          </div>

          <div className="glass-card p-6 flex flex-col justify-between">
            <div>
              <div className="w-10 h-10 rounded-xl bg-rose-50 dark:bg-rose-950 text-rose-600 flex items-center justify-center mb-4">
                <Briefcase className="w-5 h-5" />
              </div>
              <h4 className="font-bold text-base text-slate-900 dark:text-white mb-2">6. Skill-Matched Jobs</h4>
              <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
                Job preferences auto-derived from your verified skills across Bengaluru, Hyderabad, Pune & Remote, linking directly to official portals.
              </p>
            </div>
            <div className="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800 text-[11px] text-rose-600 font-semibold">
              Direct Official Apply
            </div>
          </div>

          <div className="glass-card p-6 flex flex-col justify-between">
            <div>
              <div className="w-10 h-10 rounded-xl bg-cyan-50 dark:bg-cyan-950 text-cyan-600 flex items-center justify-center mb-4">
                <Lock className="w-5 h-5" />
              </div>
              <h4 className="font-bold text-base text-slate-900 dark:text-white mb-2">7. Enterprise Security</h4>
              <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
                Strict JWT auth, bcrypt password hashing, Role-Based Access Control, and immutable security audit logs.
              </p>
            </div>
            <div className="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800 text-[11px] text-cyan-600 font-semibold">
              Defense-In-Depth Protocol
            </div>
          </div>

          <div className="glass-card p-6 flex flex-col justify-between">
            <div>
              <div className="w-10 h-10 rounded-xl bg-teal-50 dark:bg-teal-950 text-teal-600 flex items-center justify-center mb-4">
                <Sparkles className="w-5 h-5" />
              </div>
              <h4 className="font-bold text-base text-slate-900 dark:text-white mb-2">8. CareerAI Chatbot</h4>
              <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
                Personalized advisor with direct awareness of your actual test scores, skill gaps, target careers, and resume points.
              </p>
            </div>
            <div className="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800 text-[11px] text-teal-600 font-semibold">
              Student-Context Aware
            </div>
          </div>

        </div>
      </section>

      {/* UN SDG 4 Impact Section (Original EduCareer AI Section) */}
      <section id="sdg4" className="py-20 bg-gradient-to-b from-blue-50/50 via-white to-slate-50 dark:from-slate-900/50 dark:via-slate-950 dark:to-slate-950 border-t border-slate-200/80 dark:border-slate-800/80">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div>
              <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-100 dark:bg-blue-900/60 text-blue-700 dark:text-blue-300 text-xs font-bold mb-4">
                United Nations SDG 4 Alignment
              </div>
              <h2 className="text-3xl sm:text-4xl font-extrabold text-slate-900 dark:text-white tracking-tight">
                Democratizing Equitable, Data-Driven Quality Education
              </h2>
              <p className="mt-4 text-sm text-slate-600 dark:text-slate-300 leading-relaxed">
                Target 4.4 of SDG 4 calls for substantially increasing the number of youth and adults who have relevant technical and vocational skills for employment, decent jobs, and entrepreneurship across India and globally.
              </p>

              <div className="mt-6 space-y-3.5">
                <div className="flex items-start gap-3">
                  <div className="w-5 h-5 rounded-full bg-emerald-500/20 text-emerald-600 flex items-center justify-center shrink-0 mt-0.5">
                    <CheckCircle2 className="w-3.5 h-3.5" />
                  </div>
                  <p className="text-xs text-slate-700 dark:text-slate-300">
                    <strong className="text-slate-900 dark:text-white">Fair & Objective Evaluation:</strong> Removes bias through standardized, evidence-based skill testing.
                  </p>
                </div>

                <div className="flex items-start gap-3">
                  <div className="w-5 h-5 rounded-full bg-emerald-500/20 text-emerald-600 flex items-center justify-center shrink-0 mt-0.5">
                    <CheckCircle2 className="w-3.5 h-3.5" />
                  </div>
                  <p className="text-xs text-slate-700 dark:text-slate-300">
                    <strong className="text-slate-900 dark:text-white">Bridge Indian Campuses & Industry:</strong> Maps B.Tech / B.E. competencies directly to ₹ LPA industry openings.
                  </p>
                </div>

                <div className="flex items-start gap-3">
                  <div className="w-5 h-5 rounded-full bg-emerald-500/20 text-emerald-600 flex items-center justify-center shrink-0 mt-0.5">
                    <CheckCircle2 className="w-3.5 h-3.5" />
                  </div>
                  <p className="text-xs text-slate-700 dark:text-slate-300">
                    <strong className="text-slate-900 dark:text-white">Universal Portability:</strong> Blockchain-secured certificates prove competencies worldwide without centralized gatekeepers.
                  </p>
                </div>
              </div>

              <div className="mt-8">
                <Link
                  to="/register"
                  className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white text-xs font-bold transition-all shadow-md shadow-blue-500/20"
                >
                  Join the Mission <ArrowRight className="w-3.5 h-3.5" />
                </Link>
              </div>
            </div>

            <div className="glass-card p-8 bg-gradient-to-br from-white to-blue-50/30 dark:from-slate-900 dark:to-slate-800/40 border border-blue-200/60 dark:border-blue-900/40">
              <h3 className="font-bold text-base text-slate-900 dark:text-white mb-4 flex items-center gap-2">
                <TrendingUp className="w-5 h-5 text-blue-600" /> Platform SDG 4 Impact Indicators
              </h3>

              <div className="space-y-4">
                <div>
                  <div className="flex justify-between text-xs font-semibold mb-1">
                    <span className="text-slate-600 dark:text-slate-400">Target 4.4: Employability Skill Alignment</span>
                    <span className="text-blue-600 dark:text-blue-400">92%</span>
                  </div>
                  <div className="w-full h-2 bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
                    <div className="h-full bg-blue-600 rounded-full" style={{ width: '92%' }}></div>
                  </div>
                </div>

                <div>
                  <div className="flex justify-between text-xs font-semibold mb-1">
                    <span className="text-slate-600 dark:text-slate-400">Personalized Learning Paths Generated</span>
                    <span className="text-emerald-600 dark:text-emerald-400">100% Tailored</span>
                  </div>
                  <div className="w-full h-2 bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
                    <div className="h-full bg-emerald-600 rounded-full" style={{ width: '100%' }}></div>
                  </div>
                </div>

                <div>
                  <div className="flex justify-between text-xs font-semibold mb-1">
                    <span className="text-slate-600 dark:text-slate-400">Cryptographic Credential Tamper Defense</span>
                    <span className="text-indigo-600 dark:text-indigo-400">100% Immutable</span>
                  </div>
                  <div className="w-full h-2 bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
                    <div className="h-full bg-indigo-600 rounded-full" style={{ width: '100%' }}></div>
                  </div>
                </div>
              </div>

              <div className="mt-6 p-4 rounded-xl bg-blue-50 dark:bg-blue-950/40 text-[11px] text-blue-800 dark:text-blue-300 leading-relaxed border border-blue-100 dark:border-blue-900/50">
                "Education is the most powerful weapon which you can use to change the world." Providing students transparent visibility into their skills ensures no learner is left behind.
              </div>
            </div>

          </div>

        </div>
      </section>

    </div>
  );
};

export default Landing;
