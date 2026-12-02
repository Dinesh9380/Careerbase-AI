import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { Video, Mic, ShieldCheck, Play, X, AlertTriangle, Clock } from 'lucide-react';
import Badge from '../components/Badge';

const AdminProctoringPage = () => {
  const [records, setRecords] = useState([]);
  const [loading, setLoading] = useState(true);
  const [activeRecord, setActiveRecord] = useState(null);
  const [videoUrl, setVideoUrl] = useState('');
  const [loadingVideo, setLoadingVideo] = useState(false);

  useEffect(() => {
    fetchRecords();
    return () => {
      if (videoUrl) URL.revokeObjectURL(videoUrl);
    };
  }, []);

  const fetchRecords = async () => {
    try {
      const res = await api.get('/admin/proctoring');
      setRecords(res.data);
    } catch (e) {
      console.error('Failed to load proctoring records:', e);
    } finally {
      setLoading(false);
    }
  };

  const handleWatchRecording = async (record) => {
    setActiveRecord(record);
    setLoadingVideo(true);
    if (videoUrl) {
      URL.revokeObjectURL(videoUrl);
      setVideoUrl('');
    }
    try {
      const res = await api.get(`/admin/proctoring/${record.id}/media`, { responseType: 'blob' });
      const url = URL.createObjectURL(res.data);
      setVideoUrl(url);
    } catch (e) {
      alert('Recording media could not be loaded.');
    } finally {
      setLoadingVideo(false);
    }
  };

  const closePlayer = () => {
    if (videoUrl) {
      URL.revokeObjectURL(videoUrl);
    }
    setVideoUrl('');
    setActiveRecord(null);
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[50vh]">
        <div className="w-10 h-10 border-4 border-primary-600 border-t-transparent rounded-full animate-spin"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6 pb-12">

      {/* Header */}
      <div className="glass-card p-6 sm:p-8 bg-gradient-to-r from-primary-600/10 via-emerald-600/5 to-transparent border-primary-200/40">
        <div className="inline-flex items-center gap-1.5 text-xs font-bold text-primary-600 mb-1">
          <ShieldCheck className="w-4 h-4" /> Administrator Restricted Vault
        </div>
        <h1 className="text-2xl sm:text-3xl font-extrabold text-slate-900 dark:text-white">
          Assessment Camera & Mic Proctoring Vault
        </h1>
        <p className="text-xs sm:text-sm text-slate-600 dark:text-slate-400 mt-1 max-w-2xl">
          Encrypted webcam video, microphone recordings, and tab-switch telemetry captured during student skill assessments. Accessible strictly by Administrators only.
        </p>
      </div>

      {/* Records List */}
      <div className="glass-card overflow-hidden">
        <div className="px-6 py-4 border-b border-slate-100 dark:border-slate-800 flex items-center justify-between">
          <h3 className="font-bold text-sm text-slate-900 dark:text-white">Recorded Assessment Sessions</h3>
          <span className="text-xs text-slate-400">{records.length} sessions logged</span>
        </div>

        {records.length === 0 ? (
          <div className="p-10 text-center text-xs text-slate-500">
            No proctored assessment recordings captured yet. Sessions appear automatically once a candidate completes an assessment with camera & microphone active.
          </div>
        ) : (
          <div className="divide-y divide-slate-100 dark:divide-slate-800">
            {records.map((rec) => (
              <div key={rec.id} className="p-4 sm:p-6 flex flex-col lg:flex-row lg:items-center justify-between gap-4 hover:bg-slate-50/50 dark:hover:bg-slate-800/30 transition-colors">
                <div className="space-y-1.5">
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="font-bold text-sm text-slate-900 dark:text-white">{rec.student_name}</span>
                    <span className="text-xs text-slate-400">({rec.student_email})</span>
                    {rec.score_percentage !== null && (
                      <Badge variant="primary">Score: {Math.round(rec.score_percentage)}%</Badge>
                    )}
                  </div>
                  <div className="text-xs font-semibold text-slate-700 dark:text-slate-300">
                    {rec.assessment_title}
                  </div>
                  <div className="flex flex-wrap items-center gap-3 text-[11px] text-slate-500">
                    <span className="inline-flex items-center gap-1">
                      <Video className={`w-3.5 h-3.5 ${rec.camera_active ? 'text-emerald-600' : 'text-rose-500'}`} />
                      Camera: {rec.camera_active ? 'Recorded' : 'Inactive'}
                    </span>
                    <span className="inline-flex items-center gap-1">
                      <Mic className={`w-3.5 h-3.5 ${rec.mic_active ? 'text-emerald-600' : 'text-rose-500'}`} />
                      Mic: {rec.mic_active ? 'Recorded' : 'Inactive'}
                    </span>
                    <span className="inline-flex items-center gap-1">
                      <Clock className="w-3.5 h-3.5" /> {rec.duration_seconds}s
                    </span>
                    <span className={`inline-flex items-center gap-1 ${rec.tab_switch_count > 0 ? 'text-amber-600 font-bold' : ''}`}>
                      <AlertTriangle className="w-3.5 h-3.5" /> Tab Switches: {rec.tab_switch_count}
                    </span>
                    <span>{new Date(rec.recorded_at).toLocaleString()}</span>
                  </div>
                </div>

                <div className="flex items-center gap-3 shrink-0">
                  {rec.has_recording ? (
                    <button
                      onClick={() => handleWatchRecording(rec)}
                      className="px-4 py-2 rounded-xl bg-primary-600 hover:bg-primary-700 text-white font-bold text-xs shadow-sm inline-flex items-center gap-1.5"
                    >
                      <Play className="w-3.5 h-3.5" /> Watch Camera + Mic ({Math.max(1, Math.round(rec.file_size_bytes / 1024))} KB)
                    </button>
                  ) : (
                    <Badge variant="default">Telemetry Only</Badge>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Admin Video + Audio Playback Modal */}
      {activeRecord && (
        <div className="fixed inset-0 z-50 bg-slate-950/75 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="glass-card max-w-2xl w-full p-6 space-y-4">
            <div className="flex items-center justify-between pb-3 border-b border-slate-200 dark:border-slate-800">
              <div>
                <h3 className="font-bold text-base text-slate-900 dark:text-white">
                  Proctoring Recording — {activeRecord.student_name}
                </h3>
                <p className="text-xs text-slate-500">
                  {activeRecord.assessment_title} · Tab Switches: {activeRecord.tab_switch_count}
                </p>
              </div>
              <button
                onClick={closePlayer}
                className="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 dark:hover:text-white hover:bg-slate-100 dark:hover:bg-slate-800"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {loadingVideo ? (
              <div className="h-64 flex items-center justify-center">
                <div className="w-8 h-8 border-4 border-primary-600 border-t-transparent rounded-full animate-spin"></div>
              </div>
            ) : (
              <video
                src={videoUrl}
                controls
                autoPlay
                playsInline
                className="w-full rounded-xl bg-black max-h-[60vh]"
              />
            )}
          </div>
        </div>
      )}

    </div>
  );
};

export default AdminProctoringPage;
