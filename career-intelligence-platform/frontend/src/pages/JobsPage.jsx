import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import api from '../services/api';
import {
  Briefcase, MapPin, IndianRupee, ExternalLink, Search,
  Sparkles, CheckCircle2, AlertCircle, SlidersHorizontal, RefreshCw, Compass, UploadCloud
} from 'lucide-react';
import Badge from '../components/Badge';

const INDIAN_HUBS = ['All', 'Bengaluru', 'Hyderabad', 'Pune', 'Chennai', 'Noida', 'Gurugram', 'Mumbai', 'Remote'];
const WORK_MODES = ['All', 'Hybrid', 'Remote', 'On-site'];

const JobsPage = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [syncing, setSyncing] = useState(false);
  const [savingPrefs, setSavingPrefs] = useState(false);
  const [showPrefEditor, setShowPrefEditor] = useState(false);
  const [statusMsg, setStatusMsg] = useState('');

  // Filters
  const [search, setSearch] = useState('');
  const [locationFilter, setLocationFilter] = useState('All');
  const [workModeFilter, setWorkModeFilter] = useState('All');
  const [minMatch, setMinMatch] = useState(0);

  // Editable preference state
  const [prefForm, setPrefForm] = useState({
    desired_job_role: '',
    preferred_industry: '',
    preferred_location: '',
    job_preference: 'Full-Time'
  });

  useEffect(() => {
    fetchJobs();
  }, [locationFilter, workModeFilter]);

  const fetchJobs = async () => {
    try {
      const params = new URLSearchParams();
      if (search.trim()) params.append('search', search.trim());
      if (locationFilter !== 'All') params.append('location', locationFilter);
      if (workModeFilter !== 'All') params.append('work_mode', workModeFilter);
      if (minMatch > 0) params.append('min_match', String(minMatch));

      const res = await api.get(`/jobs/recommended?${params.toString()}`);
      setData(res.data);
      if (res.data?.preferences) {
        setPrefForm({
          desired_job_role: res.data.preferences.desired_job_role || '',
          preferred_industry: res.data.preferences.suggested_industries?.[0] || 'Information Technology',
          preferred_location: res.data.preferences.preferred_location || 'Bengaluru',
          job_preference: res.data.preferences.preferred_work_mode || 'Hybrid'
        });
      }
    } catch (e) {
      console.error('Failed to load skill-matched jobs:', e);
    } finally {
      setLoading(false);
    }
  };

  const handleSearchSubmit = (e) => {
    e.preventDefault();
    fetchJobs();
  };

  const handleSyncFromSkills = async () => {
    setSyncing(true);
    setStatusMsg('');
    try {
      const res = await api.post('/jobs/preferences/sync');
      setStatusMsg(res.data.message);
      await fetchJobs();
    } catch (e) {
      alert('Failed to sync job preferences from skills.');
    } finally {
      setSyncing(false);
    }
  };

  const handleSavePreferences = async (e) => {
    e.preventDefault();
    setSavingPrefs(true);
    setStatusMsg('');
    try {
      await api.put('/students/me', prefForm);
      setStatusMsg('Job preferences saved! Openings re-ranked to match your skills & preferences.');
      setShowPrefEditor(false);
      await fetchJobs();
    } catch (err) {
      alert('Could not update job preferences.');
    } finally {
      setSavingPrefs(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[60vh]">
        <div className="w-10 h-10 border-4 border-primary-600 border-t-transparent rounded-full animate-spin"></div>
      </div>
    );
  }

  const hasData = data?.has_data ?? (data?.student_skill_count > 0);
  const prefs = data?.preferences || {};
  const jobs = (data?.jobs || []).filter(j => j.match_score >= minMatch);

  if (!hasData) {
    return (
      <div className="max-w-4xl mx-auto py-12 space-y-6">
        <div className="glass-card p-10 text-center space-y-4 border-2 border-dashed border-primary-300/80 dark:border-primary-800/80">
          <div className="w-14 h-14 rounded-2xl bg-primary-50 dark:bg-primary-950/60 text-primary-600 flex items-center justify-center mx-auto">
            <UploadCloud className="w-7 h-7" />
          </div>
          <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white">
            No Job Preferences Generated Yet
          </h1>
          <p className="text-xs sm:text-sm text-slate-600 dark:text-slate-400 max-w-lg mx-auto leading-relaxed">
            Upload your resume first so AI Career Guidance can extract your technical skills, automatically derive your job preferences, and rank real Indian tech openings (₹ LPA) with direct official Apply links.
          </p>
          <div className="flex flex-wrap items-center justify-center gap-3 pt-2">
            <Link
              to="/resume"
              className="px-6 py-3 rounded-xl bg-primary-600 hover:bg-primary-700 text-white font-bold text-xs shadow-sm inline-flex items-center gap-2"
            >
              <UploadCloud className="w-4 h-4" /> Upload Resume Now
            </Link>
            <Link
              to="/assessments"
              className="px-5 py-3 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 font-semibold text-xs hover:bg-slate-50 inline-flex items-center gap-2"
            >
              Take Skill Assessment
            </Link>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-6xl mx-auto space-y-6 pb-14">

      {/* Top Header */}
      <div className="glass-card p-6 sm:p-8">
        <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div>
            <div className="inline-flex items-center gap-1.5 text-xs font-bold text-primary-600 dark:text-primary-400 mb-1.5">
              <Sparkles className="w-4 h-4" /> Skill-Driven Job Matching & Direct Official Applications
            </div>
            <h1 className="text-2xl sm:text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight">
              Jobs Matched to Your Verified Skills
            </h1>
            <p className="text-xs sm:text-sm text-slate-600 dark:text-slate-400 mt-1 max-w-2xl">
              Every opportunity below is scored against your actual skill matrix ({data?.student_skill_count || 0} verified skills) with transparent ₹ LPA bands and direct links to official company application portals.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <button
              onClick={handleSyncFromSkills}
              disabled={syncing}
              className="px-4 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs shadow-sm transition-all flex items-center gap-1.5 disabled:opacity-50"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${syncing ? 'animate-spin' : ''}`} />
              {syncing ? 'Syncing...' : 'Auto-Sync From My Skills'}
            </button>
            <button
              onClick={() => setShowPrefEditor(!showPrefEditor)}
              className="px-4 py-2.5 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 font-bold text-xs hover:bg-slate-50 dark:hover:bg-slate-700 transition-all flex items-center gap-1.5"
            >
              <SlidersHorizontal className="w-3.5 h-3.5 text-primary-600" />
              Edit Preferences
            </button>
          </div>
        </div>

        {statusMsg && (
          <div className="mt-4 p-3.5 rounded-xl bg-emerald-50 dark:bg-emerald-950/40 border border-emerald-200 dark:border-emerald-800 text-xs font-semibold text-emerald-700 dark:text-emerald-300 flex items-center gap-2">
            <CheckCircle2 className="w-4 h-4 shrink-0" />
            <span>{statusMsg}</span>
          </div>
        )}

        {/* Derived Skill-Based Preferences Strip */}
        <div className="mt-6 pt-5 border-t border-slate-100 dark:border-slate-800 grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-slate-950/60 border border-slate-200/70 dark:border-slate-800">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400 block">Target Role</span>
            <span className="text-sm font-bold text-slate-900 dark:text-white mt-0.5 block">
              {prefs.desired_job_role || 'Full Stack Developer'}
            </span>
          </div>

          <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-slate-950/60 border border-slate-200/70 dark:border-slate-800">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400 block">Suggested Roles (From Skills)</span>
            <div className="flex flex-wrap gap-1 mt-1">
              {prefs.recommended_roles?.map((r, idx) => (
                <span key={idx} className="text-[11px] font-semibold px-2 py-0.5 rounded-md bg-primary-50 dark:bg-primary-950/60 text-primary-700 dark:text-primary-300">
                  {r}
                </span>
              ))}
            </div>
          </div>

          <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-slate-950/60 border border-slate-200/70 dark:border-slate-800">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400 block">Expected CTC Band</span>
            <span className="text-sm font-extrabold text-emerald-600 dark:text-emerald-400 mt-0.5 flex items-center gap-1">
              <IndianRupee className="w-3.5 h-3.5" /> {prefs.target_ctc_inr?.replace('₹', '') || '12 – 24 LPA'}
            </span>
          </div>

          <div className="p-3.5 rounded-xl bg-slate-50 dark:bg-slate-950/60 border border-slate-200/70 dark:border-slate-800">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400 block">Location & Work Mode</span>
            <span className="text-xs font-bold text-slate-800 dark:text-slate-200 mt-0.5 block">
              {prefs.preferred_location} · {prefs.preferred_work_mode}
            </span>
          </div>
        </div>

        {/* Inline Preference Editor */}
        {showPrefEditor && (
          <form onSubmit={handleSavePreferences} className="mt-5 p-5 rounded-2xl bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div>
              <label className="block text-[11px] font-bold text-slate-600 dark:text-slate-400 mb-1">Desired Job Role</label>
              <input
                type="text"
                value={prefForm.desired_job_role}
                onChange={e => setPrefForm({ ...prefForm, desired_job_role: e.target.value })}
                placeholder="e.g. Data Scientist"
                className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-xs text-slate-900 dark:text-white outline-none focus:ring-2 focus:ring-primary-500"
              />
            </div>

            <div>
              <label className="block text-[11px] font-bold text-slate-600 dark:text-slate-400 mb-1">Preferred City / Hub</label>
              <select
                value={prefForm.preferred_location}
                onChange={e => setPrefForm({ ...prefForm, preferred_location: e.target.value })}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-xs text-slate-900 dark:text-white outline-none focus:ring-2 focus:ring-primary-500"
              >
                <option value="Bengaluru">Bengaluru</option>
                <option value="Hyderabad">Hyderabad</option>
                <option value="Pune">Pune</option>
                <option value="Chennai">Chennai</option>
                <option value="Noida">Noida / Delhi NCR</option>
                <option value="Mumbai">Mumbai</option>
                <option value="Remote (India)">Remote (India)</option>
              </select>
            </div>

            <div>
              <label className="block text-[11px] font-bold text-slate-600 dark:text-slate-400 mb-1">Work Mode Preference</label>
              <select
                value={prefForm.job_preference}
                onChange={e => setPrefForm({ ...prefForm, job_preference: e.target.value })}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-xs text-slate-900 dark:text-white outline-none focus:ring-2 focus:ring-primary-500"
              >
                <option value="Hybrid">Hybrid</option>
                <option value="Remote">Remote</option>
                <option value="On-site">On-site</option>
                <option value="Full-Time">Full-Time (Any)</option>
              </select>
            </div>

            <div className="flex items-end gap-2">
              <button
                type="submit"
                disabled={savingPrefs}
                className="w-full py-2 px-4 rounded-xl bg-primary-600 hover:bg-primary-700 text-white font-bold text-xs shadow-sm transition-all disabled:opacity-50"
              >
                {savingPrefs ? 'Saving...' : 'Save & Re-Rank Jobs'}
              </button>
            </div>
          </form>
        )}
      </div>

      {/* Filters Bar */}
      <div className="glass-card p-4 flex flex-col md:flex-row items-stretch md:items-center justify-between gap-3">
        <form onSubmit={handleSearchSubmit} className="relative flex-1">
          <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-2.5" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search by job title, company (Google, Razorpay, Zoho...), or skill..."
            className="w-full pl-10 pr-24 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-950 text-xs text-slate-900 dark:text-white outline-none focus:ring-2 focus:ring-primary-500"
          />
          <button
            type="submit"
            className="absolute right-1.5 top-1 px-3 py-1.5 rounded-lg bg-primary-600 text-white text-[11px] font-bold hover:bg-primary-700"
          >
            Search
          </button>
        </form>

        <div className="flex flex-wrap items-center gap-2">
          <select
            value={locationFilter}
            onChange={(e) => setLocationFilter(e.target.value)}
            className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-950 text-xs font-semibold text-slate-700 dark:text-slate-200 outline-none"
          >
            {INDIAN_HUBS.map(hub => (
              <option key={hub} value={hub}>{hub === 'All' ? 'All Indian Cities' : hub}</option>
            ))}
          </select>

          <select
            value={workModeFilter}
            onChange={(e) => setWorkModeFilter(e.target.value)}
            className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-950 text-xs font-semibold text-slate-700 dark:text-slate-200 outline-none"
          >
            {WORK_MODES.map(m => (
              <option key={m} value={m}>{m === 'All' ? 'All Work Modes' : m}</option>
            ))}
          </select>

          <select
            value={minMatch}
            onChange={(e) => setMinMatch(Number(e.target.value))}
            className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-950 text-xs font-semibold text-slate-700 dark:text-slate-200 outline-none"
          >
            <option value={0}>Any Skill Match</option>
            <option value={50}>50%+ Skill Match</option>
            <option value={70}>70%+ Skill Match</option>
          </select>
        </div>
      </div>

      {/* Results Count */}
      <div className="flex items-center justify-between text-xs text-slate-500 px-1">
        <span>
          Showing <strong className="text-slate-900 dark:text-white">{jobs.length}</strong> skill-ranked openings across top official career portals
        </span>
        <Link to="/skills" className="text-primary-600 font-semibold hover:underline flex items-center gap-1">
          <Compass className="w-3.5 h-3.5" /> Update Verified Skills
        </Link>
      </div>

      {/* Jobs Grid */}
      {jobs.length === 0 ? (
        <div className="glass-card p-10 text-center space-y-3">
          <AlertCircle className="w-10 h-10 text-slate-400 mx-auto" />
          <h3 className="font-bold text-base text-slate-900 dark:text-white">No jobs match current filters</h3>
          <p className="text-xs text-slate-500">Try clearing your city or minimum match filters to view all skill-ranked opportunities.</p>
          <button
            onClick={() => { setSearch(''); setLocationFilter('All'); setWorkModeFilter('All'); setMinMatch(0); fetchJobs(); }}
            className="px-4 py-2 rounded-xl bg-primary-600 text-white text-xs font-bold"
          >
            Reset All Filters
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
          {jobs.map((job) => (
            <div key={job.id} className="glass-card p-6 flex flex-col justify-between hover:border-primary-400/70 transition-all">
              <div>
                {/* Header Row */}
                <div className="flex items-start justify-between gap-3">
                  <div className="flex items-start gap-3.5">
                    <div className="w-11 h-11 rounded-xl bg-slate-900 dark:bg-slate-800 text-white flex items-center justify-center font-extrabold text-base shrink-0">
                      {job.company_short}
                    </div>
                    <div>
                      <h3 className="font-bold text-base text-slate-900 dark:text-white leading-snug">
                        {job.title}
                      </h3>
                      <div className="text-xs font-semibold text-slate-600 dark:text-slate-300 mt-0.5">
                        {job.company} · <span className="text-slate-400 font-normal">{job.experience}</span>
                      </div>
                    </div>
                  </div>

                  <div className="text-right shrink-0">
                    <Badge variant={job.match_score >= 75 ? 'success' : (job.match_score >= 55 ? 'primary' : 'warning')}>
                      {Math.round(job.match_score)}% Skill Match
                    </Badge>
                  </div>
                </div>

                {/* Metadata Badges */}
                <div className="mt-4 flex flex-wrap items-center gap-3 text-xs text-slate-600 dark:text-slate-300">
                  <span className="inline-flex items-center gap-1 font-bold text-emerald-600 dark:text-emerald-400">
                    <IndianRupee className="w-3.5 h-3.5" /> {job.salary_inr.replace('₹', '')}
                  </span>
                  <span className="inline-flex items-center gap-1">
                    <MapPin className="w-3.5 h-3.5 text-slate-400" /> {job.location}
                  </span>
                  <span className="px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800 text-[11px] font-medium">
                    {job.work_mode}
                  </span>
                </div>

                <p className="mt-3 text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
                  {job.highlights}
                </p>

                {/* Skill Alignment Breakdown */}
                <div className="mt-4 space-y-2">
                  {job.matched_skills?.length > 0 && (
                    <div className="flex flex-wrap items-center gap-1.5">
                      <span className="text-[10px] font-bold uppercase tracking-wider text-emerald-600 mr-1">Matched:</span>
                      {job.matched_skills.map((ms, idx) => (
                        <span key={idx} className="px-2 py-0.5 rounded-md bg-emerald-50 dark:bg-emerald-950/40 text-emerald-700 dark:text-emerald-300 border border-emerald-200/60 dark:border-emerald-800/60 text-[11px] font-semibold">
                          {ms.name} ({Math.round(ms.student_score)}%)
                        </span>
                      ))}
                    </div>
                  )}

                  {job.missing_skills?.length > 0 && (
                    <div className="flex flex-wrap items-center gap-1.5">
                      <span className="text-[10px] font-bold uppercase tracking-wider text-amber-600 mr-1">Upskill:</span>
                      {job.missing_skills.map((gs, idx) => (
                        <span key={idx} className="px-2 py-0.5 rounded-md bg-amber-50 dark:bg-amber-950/30 text-amber-700 dark:text-amber-300 border border-amber-200/60 dark:border-amber-800/60 text-[11px] font-medium">
                          {gs.name} (Need {gs.required}%)
                        </span>
                      ))}
                    </div>
                  )}
                </div>
              </div>

              {/* Footer Action Row with Direct Official Website Redirect */}
              <div className="mt-5 pt-4 border-t border-slate-100 dark:border-slate-800 flex items-center justify-between gap-3">
                <span className="text-[11px] text-slate-400 font-medium truncate">
                  Portal: {job.portal_name}
                </span>

                <div className="flex items-center gap-2 shrink-0">
                  {job.missing_skills?.length > 0 && (
                    <Link
                      to="/roadmap"
                      className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 text-xs font-semibold text-slate-600 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800 transition-colors"
                    >
                      Bridge Gaps
                    </Link>
                  )}

                  <a
                    href={job.apply_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="px-4 py-2 rounded-xl bg-primary-600 hover:bg-primary-700 text-white font-bold text-xs shadow-sm transition-all inline-flex items-center gap-1.5"
                  >
                    Apply on Official Site <ExternalLink className="w-3.5 h-3.5" />
                  </a>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}

    </div>
  );
};

export default JobsPage;
