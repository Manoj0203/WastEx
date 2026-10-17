import { useEffect, useRef, useState } from 'react'
import './App.css'
<<<<<<< Updated upstream
=======
import MatchMap from './MatchMap'
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';

>>>>>>> Stashed changes

// 🤖 MOCK AI ENGINE for Feasibility Dashboard
function calculateAiAnalysis(data) {
  const baseScore = Math.floor(Math.random() * 15) + 80;
  return {
    buyerName: "GreenCycle Industries Pvt. Ltd.",
    industry: "Recycling & Material Recovery",
    location: data.location || "Chennai, Tamil Nadu",
    overallScore: baseScore,
    scores: {
      profit: Math.floor(Math.random() * 10) + 85,
      transport: Math.floor(Math.random() * 20) + 70,
      environment: Math.floor(Math.random() * 5) + 90,
    },
    insights: [
      { title: "High feasibility for recycling", desc: "Low contamination and good moisture level." },
      { title: "Strong market demand", desc: "Multiple industries are actively buying this waste type." },
      { title: "Positive environmental impact", desc: `Estimated 2.4 tons of CO2e reduction.` }
    ]
  };
}

function App() {
  // Navigation & Theme States
  const [activeView, setActiveView] = useState('login');
  const [theme, setTheme] = useState('dark');
  const [effectiveTheme, setEffectiveTheme] = useState('dark');

  useEffect(() => {
    setEffectiveTheme(theme);
  }, [theme]);

  // User Profile & Settings States
  const [userName, setUserName] = useState('');
  const [loginInputName, setLoginInputName] = useState('');
  const [userEmail, setUserEmail] = useState('');
  const [companyUrl, setCompanyUrl] = useState('');
  const [showProfileMenu, setShowProfileMenu] = useState(false);

  // Data States
  const [formData, setFormData] = useState({
    wasteType: '', quantity: '', unit: 'kg', moisture: '', contamination: '', location: ''
  });
  const [aiResult, setAiResult] = useState(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const submissionInProgress = useRef(false);

  // 📝 My Submissions State 
<<<<<<< Updated upstream
  const [submissions, setSubmissions] = useState([]);
  const [editingId, setEditingId] = useState(null); 

  useEffect(() => {
    if (activeView !== 'submissions') return;

    let isCurrent = true;
    const fetchSubmissions = async () => {
      try {
        const queryParams = new URLSearchParams({ user_name: userName.trim().toLowerCase() });
        const response = await fetch(`http://127.0.0.1:8000/seller?${queryParams.toString()}`);
        if (!response.ok) throw new Error('Failed to fetch submissions');
        const data = await response.json();
        if (isCurrent) {
          setSubmissions(Array.isArray(data) ? data.map(submission => ({
            id: submission.id,
            timestamp: new Date(submission.created_at).getTime(),
            wasteType: submission.waste_type,
            quantity: submission.quantity,
            unit: submission.unit,
            moisture: submission.moisture,
            contamination: submission.contaminants,
            location: `${submission.district}, ${submission.state}`
          })) : []);
        }
      } catch {
        if (isCurrent) setSubmissions([]);
      }
    };

    fetchSubmissions();
    return () => {
      isCurrent = false;
    };
  }, [activeView, userName]);
=======
  // 📦 Mock Data for Recent Matches (so it's not empty)
  const [submissions, setSubmissions] = useState([
    {
      id: 1,
      timestamp: Date.now() - 1000 * 60 * 60 * 2, // 2 hours ago
      wasteType: 'Metal Scrap',
      quantity: 500,
      unit: 'kg',
      location: 'Coimbatore',
      backendResponse: null
    },
    {
      id: 2,
      timestamp: Date.now() - 1000 * 60 * 60 * 5, // 5 hours ago
      wasteType: 'E-Waste',
      quantity: 1.2,
      unit: 'Tons',
      location: 'Chennai',
      backendResponse: null
    }
  ]);
  const [editingId, setEditingId] = useState(null);
>>>>>>> Stashed changes

  // 📈 Dynamic Graph State
  // Initialize with historical data up to the current month
  const [impactData, setImpactData] = useState([
    { month: 'Apr', waste: 500, co2: 550 },
    { month: 'May', waste: 800, co2: 850 },
    { month: 'Jun', waste: 1000, co2: 1050 },
    { month: 'Jul', waste: 1200, co2: 1200 },
    { month: 'Aug', waste: 1500, co2: 1600 },
    { month: 'Sep', waste: 1700, co2: 1850 },
    { month: 'Oct', waste: 2000, co2: 2200 }
  ]);

  // 📦 Mock Data for Previously Sold Items
  const [soldItems] = useState([
    {
      id: 101,
      wasteType: 'Metal Scrap', quantity: '500', unit: 'kg', date: 'Sept 20, 2026',
      feasibilityData: {
        wasteType: 'Metal Scrap', quantity: '500', unit: 'kg', moisture: '5', location: 'Coimbatore, Tamil Nadu',
        buyerName: "SteelWorks Factory", industry: "Metal Recycling", location: "Coimbatore, Tamil Nadu",
        overallScore: 94, scores: { profit: 92, transport: 88, environment: 95 },
        insights: [
          { title: "High value metal", desc: "Premium pricing for sorted scrap." },
          { title: "Local buyer", desc: "Low transport footprint." },
          { title: "Emissions saved", desc: "1.2 tons CO2e reduced." }
        ]
      }
    }
  ]);

  // --- Handlers ---
  const handleChange = (e) => setFormData({ ...formData, [e.target.name]: e.target.value })

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (submissionInProgress.current) return;
    submissionInProgress.current = true;
    setIsSubmitting(true);

    const [districtPart, ...stateParts] = formData.location.split(',').map(part => part.trim());
    const district = stateParts.length ? districtPart : formData.location;
    const state = stateParts.length ? stateParts.join(', ') : formData.location;
    const queryParams = new URLSearchParams({
      user_name: userName.trim().toLowerCase(),
      waste_type: formData.wasteType,
      quantity: formData.quantity,
      unit: formData.unit,
      moisture: formData.moisture,
      contaminants: formData.contamination,
      state,
      district
    });

    if (editingId) {
      setSubmissions(submissions.map(sub => sub.id === editingId ? { ...formData, id: editingId, timestamp: sub.timestamp } : sub));
      setEditingId(null);
    } else {
      const newSubmission = { id: Date.now(), timestamp: Date.now(), ...formData };
      setSubmissions([newSubmission, ...submissions]);

      // Make graph dynamic: Append the new submission as a new point on the graph!
      setImpactData(prev => {
        const dateStr = new Date().toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
        const lastData = prev.length > 0 ? prev[prev.length - 1] : { waste: 0, co2: 0 };
        const addedWaste = Number(formData.quantity) || 0;
        const addedCo2 = addedWaste * 1.2;

        return [...prev, {
          month: dateStr, 
          waste: lastData.waste + addedWaste,
          co2: lastData.co2 + addedCo2
        }];
      });
    }

    const analysis = calculateAiAnalysis(formData);
    setAiResult({ ...formData, ...analysis, backendResponse: null });
    setActiveView('dashboard');

    try {
      const response = await fetch(`http://127.0.0.1:8000/seller?${queryParams.toString()}`, {
        method: 'POST'
      });
      const backendData = await response.json();
      console.log(backendData);

      let extractedFeasibility = null;
      if (backendData && backendData.reasoning) {
        const lines = backendData.reasoning.split('\n');
        const fLineIndex = lines.findIndex(l => l.toLowerCase().startsWith('feasibility:'));
        if (fLineIndex !== -1) {
          extractedFeasibility = lines[fLineIndex].substring(12).trim();
          lines.splice(fLineIndex, 1);
          backendData.reasoning = lines.join('\n');
        }
      }

      setAiResult(prev => ({ ...prev, backendResponse: backendData, feasibilityText: extractedFeasibility }));
    } catch (error) {
      console.error('Failed to submit waste to the backend API:', error);
      setAiResult(prev => ({ ...prev, backendResponse: "Error connecting to AI Backend: " + error.message }));
    } finally {
      submissionInProgress.current = false;
      setIsSubmitting(false);
    }
  }

  const handleEditSubmission = (sub) => {
    setFormData({
      wasteType: sub.wasteType, quantity: sub.quantity, unit: sub.unit,
      moisture: sub.moisture, contamination: sub.contamination, location: sub.location
    });
    setEditingId(sub.id);
    setActiveView('submit');
  }

  const resetForm = () => {
    setFormData({ wasteType: '', quantity: '', unit: 'kg', moisture: '', contamination: '', location: '' });
    setEditingId(null);
  }

  const handleLogin = () => {
    if (!loginInputName.trim()) {
      alert("Please enter your name to sign in.");
      return;
    }
    const parsedName = loginInputName.trim();
    setUserName(parsedName);
    setUserEmail(`${parsedName.toLowerCase().replace(/\s+/g, '')}@company.com`);
    setActiveView('dashboard');
  }

  const handleLogout = () => {
    setUserName('');
    setLoginInputName('');
    setActiveView('login');
  }

  const getInitials = (name) => {
    if (!name) return 'U';
    const parts = name.trim().split(' ');
    if (parts.length > 1) return (parts[0][0] + parts[1][0]).toUpperCase();
    return name.substring(0, 2).toUpperCase();
  }

  const getEditStatus = (timestamp) => {
    const twoHoursInMs = 2 * 60 * 60 * 1000;
    const timeLeft = (timestamp + twoHoursInMs) - Date.now();
    if (timeLeft <= 0) return { editable: false, text: 'Locked 🔒' };
    const minutesLeft = Math.floor(timeLeft / 1000 / 60);
    if (minutesLeft > 60) return { editable: true, text: `${Math.floor(minutesLeft / 60)}h ${minutesLeft % 60}m left to edit` };
    return { editable: true, text: `${minutesLeft}m left to edit` };
  }

  function renderPathwayReasoning(text) {
    if (!text) return null;
    const lines = text.split('\n').map(l => l.trim()).filter(Boolean);

    return (
      <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          {lines.map((line, idx) => {
            if (line.toLowerCase().startsWith('note:')) {
              return (
                <p key={idx} style={{ fontSize: '13px', color: 'var(--text-muted)', margin: 0, fontStyle: 'italic', background: 'var(--bg-color)', padding: '10px 14px', borderRadius: '8px', borderLeft: '3px solid var(--border)' }}>
                  💡 {line.replace(/^note:\s*/i, '')}
                </p>
              );
            }
            const steps = line.split('->').map(s => s.trim()).filter(Boolean);
            if (steps.length < 2) {
              return <p key={idx} style={{ fontSize: '13px', margin: 0 }}>{line}</p>;
            }
            return (
              <div key={idx} style={{ display: 'flex', flexWrap: 'wrap', alignItems: 'center', gap: '8px' }}>
                {steps.map((step, i) => (
                  <span key={i} style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                    <span style={{
                      background: i === 0 ? 'var(--primary-light)' : 'var(--bg-color)',
                      color: i === 0 ? 'var(--primary)' : 'var(--text-main)',
                      padding: '6px 12px',
                      borderRadius: '8px',
                      fontSize: '13px',
                      fontWeight: i === steps.length - 1 ? 700 : 500,
                      border: '1px solid var(--border)'
                    }}>
                      {step}
                    </span>
                    {i < steps.length - 1 && <span style={{ color: 'var(--primary)' }}>➔</span>}
                  </span>
                ))}
              </div>
            );
          })}
        </div>
      </div>
    );
  }


  // ==========================================
  // MAIN RENDER 
  // ==========================================
  return (
    <div className="app-root" data-theme={effectiveTheme}>

      {/* 1. LOGIN PAGE */}
      {activeView === 'login' ? (
        <div className="login-container">

          <div className="login-left" style={{ paddingBottom: 0, display: 'flex', flexDirection: 'column' }}>
            <div style={{ flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
              <div className="logo-container" style={{ padding: 0, marginBottom: '60px' }}>
                🌿 <span>WASTEX</span>
              </div>
              <h1>Smarter Waste Management<br /><span>for a Greener Tomorrow</span></h1>
              <p>WASTEX helps industries track, manage and optimize waste streams — turning waste into value and building a more sustainable future.</p>

              <div className="login-features">
                <div className="feature-item">
                  <div style={{ color: 'var(--primary)', fontSize: '24px' }}>⊘</div>
                  <h4>Track Waste</h4>
                  <p>Gain real-time visibility across your operations.</p>
                </div>
                <div className="feature-item">
                  <div style={{ color: 'var(--primary)', fontSize: '24px' }}>♻️</div>
                  <h4>Optimize Resources</h4>
                  <p>Reduce costs and improve efficiency.</p>
                </div>
              </div>
            </div>

            <div style={{ marginTop: 'auto', marginLeft: '-60px', marginRight: '-60px', display: 'flex', alignItems: 'flex-end', pointerEvents: 'none' }}>
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 250" style={{ width: '100%', display: 'block' }}>
                <path d="M 100 100 Q 150 50 200 100 Q 250 50 300 100" fill="none" stroke="var(--primary)" strokeWidth="4" strokeLinecap="round" opacity="0.2" />
                <path d="M 500 80 Q 550 30 600 80 Q 650 30 700 80" fill="none" stroke="var(--primary)" strokeWidth="4" strokeLinecap="round" opacity="0.2" />
                <path d="M 0 250 L 0 180 Q 200 120 400 180 T 800 150 L 800 250 Z" fill="var(--primary)" opacity="0.1" />
                <path d="M 0 250 L 0 200 Q 300 150 500 220 T 800 190 L 800 250 Z" fill="var(--primary)" opacity="0.15" />
                <rect x="150" y="120" width="30" height="130" fill="var(--primary)" opacity="0.7" />
                <rect x="200" y="80" width="40" height="170" fill="var(--primary)" opacity="0.6" />
                <rect x="100" y="160" width="120" height="90" fill="var(--primary)" opacity="0.9" />
                <polygon points="100,160 160,110 220,160" fill="var(--primary)" />
                <rect x="250" y="140" width="180" height="110" fill="var(--primary)" opacity="0.8" />
                <rect x="450" y="170" width="150" height="80" fill="var(--primary)" opacity="0.9" />
                <polygon points="450,170 525,120 600,170" fill="var(--primary)" />
                <rect x="620" y="150" width="100" height="100" fill="var(--primary)" opacity="0.8" />
                <rect x="120" y="180" width="15" height="15" fill="var(--bg-color)" opacity="0.8" />
                <rect x="150" y="180" width="15" height="15" fill="var(--bg-color)" opacity="0.8" />
                <rect x="180" y="180" width="15" height="15" fill="var(--bg-color)" opacity="0.8" />
                <rect x="280" y="160" width="20" height="20" fill="var(--bg-color)" opacity="0.8" />
                <rect x="320" y="160" width="20" height="20" fill="var(--bg-color)" opacity="0.8" />
                <rect x="360" y="160" width="20" height="20" fill="var(--bg-color)" opacity="0.8" />
                <rect x="0" y="240" width="800" height="10" fill="var(--primary)" />
              </svg>
            </div>
          </div>

          <div className="login-right">
            <div className="login-form-container">
              <div style={{ textAlign: 'center', marginBottom: '40px' }}>
                <h2 style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '8px' }}>
                  🌿 <span style={{ color: 'var(--primary)', fontWeight: 800 }}>WASTEX</span>
                </h2>
              </div>

              <h2>Welcome back</h2>
              <p>Sign in to continue to your account</p>

              <div className="input-group">
                <label>Full Name</label>
                <input type="text" placeholder="👤 Enter your name" value={loginInputName} onChange={(e) => setLoginInputName(e.target.value)} />
              </div>
              <div className="input-group">
                <label>Email Address</label>
                <input type="email" placeholder="✉️ you@company.com" />
              </div>
              <div className="input-group">
                <label>Password</label>
                <input type="password" placeholder="🔒 Enter your password" />
              </div>

              <button className="btn-primary" style={{ marginBottom: '20px' }} onClick={handleLogin}>
                Sign In ➔
              </button>
            </div>
          </div>
        </div>

      ) : (

        /* 2. MAIN APP FRAME */
        <>
          <div className="sidebar">
            <div className="logo-container">🌿 <span>WASTEX</span></div>

            <div className={`nav-item ${activeView === 'dashboard' ? 'active' : ''}`} onClick={() => { setActiveView('dashboard'); setAiResult(null); }}>
              🏠 Dashboard
            </div>
            <div className={`nav-item ${activeView === 'submit' ? 'active' : ''}`} onClick={() => { setActiveView('submit'); resetForm(); }}>
              📄 Submit Waste
            </div>
            <div className={`nav-item ${activeView === 'submissions' ? 'active' : ''}`} onClick={() => setActiveView('submissions')}>
              🕒 My Submissions
            </div>
            {/* <div className={`nav-item ${activeView === 'sold' ? 'active' : ''}`} onClick={() => setActiveView('sold')}>
              📦 Sold Items
            </div> */}
            <div className={`nav-item ${activeView === 'settings' ? 'active' : ''}`} onClick={() => setActiveView('settings')}>
              ⚙️ Settings
            </div>
            
            <div className={`nav-item ${activeView === 'about' ? 'active' : ''}`} onClick={() => setActiveView('about')}>
              ℹ️ About the Project
            </div>

            <div style={{ marginTop: 'auto', padding: '20px' }}>
              <div style={{ background: 'var(--primary-light)', padding: '16px', borderRadius: '12px', textAlign: 'center' }}>
                <div style={{ fontSize: '24px', marginBottom: '8px' }}>🌿</div>
                <p style={{ fontSize: '12px', margin: 0, color: 'var(--primary)', fontWeight: 500 }}>Better waste management today, a cleaner tomorrow.</p>
              </div>
            </div>
          </div>

          <div className="main-content">
            <div className="topbar">
              <select 
                className="theme-toggle-btn" 
                value={theme}
                onChange={(e) => setTheme(e.target.value)}
                style={{ cursor: 'pointer', outline: 'none', width: '135px' }}
              >
                <option value="dark">🌙 Dark Mode</option>
                <option value="light">☀️ Light Mode</option>
              </select>

              {userName ? (
                <div style={{ position: 'relative' }}>
                  <div 
                    className="user-profile" 
                    onClick={() => setShowProfileMenu(!showProfileMenu)} 
                    style={{ cursor: 'pointer', padding: '5px 15px', borderRadius: '20px', background: showProfileMenu ? 'var(--border)' : 'transparent', transition: '0.2s' }}
                  >
                    <div className="avatar">{getInitials(userName)}</div>
                    {userName} <span style={{ fontSize: '10px', marginLeft: '5px' }}>▼</span>
                  </div>

                  {showProfileMenu && (
                    <div 
                      className="card" 
                      style={{ 
                        position: 'absolute', top: '100%', right: 0, marginTop: '10px', 
                        width: '220px', zIndex: 1000, padding: '15px',
                        display: 'flex', flexDirection: 'column', gap: '10px',
                        boxShadow: '0 10px 25px rgba(0,0,0,0.1)'
                      }}
                      onMouseLeave={() => setShowProfileMenu(false)}
                    >
                      <div style={{ borderBottom: '1px solid var(--border)', paddingBottom: '10px' }}>
                        <div style={{ fontWeight: 700, fontSize: '15px' }}>{userName}</div>
                        <div style={{ fontSize: '12px', color: 'var(--text-muted)', wordBreak: 'break-all' }}>{userEmail}</div>
                      </div>
                      
                      <div 
                        style={{ cursor: 'pointer', padding: '8px', fontSize: '14px', borderRadius: '6px', transition: '0.2s', display: 'flex', alignItems: 'center', gap: '8px' }}
                        onMouseEnter={(e) => e.target.style.background = 'var(--bg-color)'}
                        onMouseLeave={(e) => e.target.style.background = 'transparent'}
                        onClick={() => { setActiveView('settings'); setShowProfileMenu(false); }}
                      >
                        ⚙️ Settings
                      </div>
                      
                      <div 
                        style={{ cursor: 'pointer', padding: '8px', fontSize: '14px', borderRadius: '6px', color: '#ef4444', transition: '0.2s', display: 'flex', alignItems: 'center', gap: '8px' }}
                        onMouseEnter={(e) => e.target.style.background = 'rgba(239, 68, 68, 0.1)'}
                        onMouseLeave={(e) => e.target.style.background = 'transparent'}
                        onClick={() => { handleLogout(); setShowProfileMenu(false); }}
                      >
                        🚪 Logout
                      </div>
                    </div>
                  )}
                </div>
              ) : (
                <button className="btn-primary" style={{ width: 'auto', padding: '8px 24px' }} onClick={() => setActiveView('login')}>Login</button>
              )}
            </div>

            {/* --- VIEWS --- */}

            {/* A. DASHBOARD VIEW */}
            {activeView === 'dashboard' && (
              <div className="page-container">

                {/* DEFAULT DASHBOARD (When no waste is submitted yet) */}
                {!aiResult ? (
                  <>
                    <h1>Welcome back, {userName.split(' ')[0]} 👋</h1>
                    <p className="page-desc">Overview of the WastEx platform and real-time market demand.</p>

                    {/* Stats Row */}
                    <div style={{ display: 'flex', gap: '20px', marginBottom: '30px' }}>
                      <div className="card" style={{ flex: 1, display: 'flex', alignItems: 'center', gap: '15px', padding: '20px' }}>
                        <div style={{ fontSize: '28px', background: 'var(--primary-light)', padding: '12px', borderRadius: '12px' }}>🌍</div>
                        <div>
                          <p style={{ margin: 0, fontSize: '12px', color: 'var(--text-muted)', fontWeight: 600 }}>CO2 EMISSIONS SAVED</p>
                          <h2 style={{ margin: '4px 0 0 0' }}>123.8 Tons</h2>
                        </div>
                      </div>
                      <div className="card" style={{ flex: 1, display: 'flex', alignItems: 'center', gap: '15px', padding: '20px' }}>
                        <div style={{ fontSize: '28px', background: 'var(--primary-light)', padding: '12px', borderRadius: '12px' }}>♻️</div>
                        <div>
                          <p style={{ margin: 0, fontSize: '12px', color: 'var(--text-muted)', fontWeight: 600 }}>TOTAL WASTE PROCESSED</p>
                          <h2 style={{ margin: '4px 0 0 0' }}>103,134 kg</h2>
                        </div>
                      </div>
                    </div>

                    <div className="dashboard-grid">
                      <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
                        {/* Impact Over Time Graph */}
                        <div className="card" style={{ padding: '30px', flexGrow: 1 }}>
                          <h3 style={{ margin: '0 0 5px 0' }}>Impact Over Time</h3>
                          <p style={{ fontSize: '13px', color: 'var(--text-muted)', margin: '0 0 30px 0' }}>Monthly trend of waste processed vs CO2 saved.</p>
                          
                          <div style={{ width: '100%', height: '300px' }}>
                            <ResponsiveContainer width="100%" height="100%">
                              <AreaChart data={impactData} margin={{ top: 10, right: 0, left: -20, bottom: 0 }}>
                                <defs>
                                  <linearGradient id="colorCo2" x1="0" y1="0" x2="0" y2="1">
                                    <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.3}/>
                                    <stop offset="95%" stopColor="#3b82f6" stopOpacity={0}/>
                                  </linearGradient>
                                  <linearGradient id="colorWaste" x1="0" y1="0" x2="0" y2="1">
                                    <stop offset="5%" stopColor="#22543d" stopOpacity={0.8}/>
                                    <stop offset="95%" stopColor="#22543d" stopOpacity={0.1}/>
                                  </linearGradient>
                                </defs>
                                <XAxis dataKey="month" axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: 'var(--text-muted)' }} dy={10} />
                                <YAxis axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: 'var(--text-muted)' }} />
                                <Tooltip />
                                <Area type="monotone" dataKey="co2" stroke="#3b82f6" fillOpacity={1} fill="url(#colorCo2)" strokeWidth={2} />
                                <Area type="monotone" dataKey="waste" stroke="var(--primary)" fillOpacity={1} fill="url(#colorWaste)" strokeWidth={2} />
                              </AreaChart>
                            </ResponsiveContainer>
                          </div>
                        </div>
                      </div>

                      <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
                        {/* CTA */}
                        <div className="card" style={{ background: 'var(--primary-light)', border: '1px solid var(--primary)', textAlign: 'center' }}>
                          <div style={{ fontSize: '48px', marginBottom: '10px' }}>📄</div>
                          <h3 style={{ color: 'var(--primary)', margin: '0 0 10px 0' }}>Ready to sell?</h3>
                          <p style={{ fontSize: '13px', color: 'var(--text-main)', marginBottom: '20px' }}>Instantly find verified buyers and get an AI report.</p>
                          <button className="btn-primary" onClick={() => setActiveView('submit')}>Submit Waste ➔</button>
                        </div>

                        {/* Recent Matches */}
                        <div className="card">
                          <h3 style={{ margin: '0 0 15px 0' }}>⚡ Recent Matches</h3>
                          <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
                            {submissions.length === 0 ? (
                              <p style={{ margin: 0, fontSize: '13px', color: 'var(--text-muted)' }}>No matches yet. Submit some waste!</p>
                            ) : (
                              submissions.slice(0, 3).map((sub) => {
                                const timeStr = new Date(sub.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
                                return (
                                  <div key={sub.id} style={{ display: 'flex', alignItems: 'center', gap: '15px', cursor: 'pointer' }} onClick={() => { setAiResult({ ...sub, backendResponse: null }); setActiveView('dashboard'); }}>
                                    <div style={{ background: 'var(--bg-color)', padding: '10px', borderRadius: '8px', fontSize: '18px' }}>
                                      {sub.wasteType && sub.wasteType.toLowerCase().includes('metal') ? '🏭' : '♻️'}
                                    </div>
                                    <div>
                                      <h4 style={{ margin: '0 0 4px 0', fontSize: '13px' }}>{sub.quantity}{sub.unit} {sub.wasteType}</h4>
                                      <p style={{ margin: 0, fontSize: '12px', color: 'var(--text-muted)' }}>{sub.location || 'Unknown'} • {timeStr}</p>
                                    </div>
                                  </div>
                                );
                              })
                            )}
                          </div>
                        </div>
                      </div>
                    </div>
                  </>
                ) : (

                  /* FEASIBILITY DASHBOARD (When waste is submitted/viewed) */
                  <>
                    <h1>Feasibility Report for {aiResult.wasteType}</h1>
                    <p className="page-desc">Here's how your waste can create value.</p>

                    <div className="dashboard-grid">
                      <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
                        <div className="card">
                          <div className="subtitle" style={{ display: 'inline-block', background: 'var(--primary-light)', padding: '4px 8px', borderRadius: '4px' }}>✨ AI Match Found</div>
                          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginTop: '10px' }}>
                            <div>
                              <h2 style={{ margin: '0 0 4px 0' }}>Recommended Buyer</h2>
                              <p style={{ margin: 0, fontSize: '13px', color: 'var(--text-muted)' }}>Based on feasibility analysis and industry matching</p>
                            </div>
                            <div style={{ textAlign: 'right' }}>
                              <div style={{ color: 'var(--primary)', fontWeight: 800, fontSize: '24px' }}>{aiResult.feasibilityText || `-%`}</div>
                              <div style={{ fontSize: '12px', color: 'var(--text-muted)', fontWeight: 600 }}>Feasibility Score</div>
                            </div>
                          </div>

                          <hr style={{ border: 'none', borderTop: '1px solid var(--border)', margin: '20px 0' }} />

                          <div className="buyer-card">
                            <div style={{ width: '60px', height: '60px', background: 'var(--primary-light)', color: 'var(--primary)', borderRadius: '12px', display: 'flex', justifyContent: 'center', alignItems: 'center', fontSize: '24px' }}>🏭</div>
                            <div style={{ flex: 1 }}>
                              <h3 style={{ margin: '0 0 8px 0' }}>{aiResult.buyerName}</h3>
                              <p style={{ margin: '0 0 4px 0', fontSize: '13px', color: 'var(--text-muted)' }}>📍 {aiResult.location}</p>
                              <p style={{ margin: '0 0 4px 0', fontSize: '13px', color: 'var(--text-muted)' }}>♻️ {aiResult.industry}</p>
                            </div>
                            <div style={{ flex: 1, paddingLeft: '20px', borderLeft: '1px solid var(--border)' }}>
                              <h4 style={{ margin: '0 0 10px 0', fontSize: '14px' }}>Why this match?</h4>
                              <p style={{ margin: '0 0 6px 0', fontSize: '13px', color: 'var(--text-muted)' }}>✔️ High demand for your waste type</p>
                              <p style={{ margin: '0', fontSize: '13px', color: 'var(--text-muted)' }}>✔️ Efficient logistics</p>
                            </div>
                          </div>
                        </div>

                        {aiResult.backendResponse && (
                          <div className="card">
                            <h3 style={{ margin: '0 0 20px 0', display: 'flex', alignItems: 'center', gap: '8px' }}>
                              <span style={{ color: 'var(--primary)' }}>🤖</span> AI Detailed Analysis
                            </h3>
                            {typeof aiResult.backendResponse === 'object' && aiResult.backendResponse.reasoning ? (
                              <div style={{ padding: '20px', background: 'rgba(59, 130, 246, 0.05)', borderRadius: '12px', border: '1px solid rgba(59, 130, 246, 0.2)' }}>
                                {renderPathwayReasoning(aiResult.backendResponse.reasoning)}
                              </div>
                            ) : (
                              <div style={{ padding: '15px', background: 'var(--bg-color)', borderRadius: '8px', fontSize: '13px', whiteSpace: 'pre-wrap' }}>
                                {typeof aiResult.backendResponse === 'object' ? JSON.stringify(aiResult.backendResponse, null, 2) : String(aiResult.backendResponse)}
                              </div>
                            )}
                          </div>
                        )}

                        <div className="card">
                          <h3 style={{ margin: '0 0 20px 0' }}>Score Breakdown</h3>
                          <div className="chart-container">
                            <div className="chart-col"><div className="bar profit" style={{ height: `${aiResult.scores.profit}%` }}>{aiResult.scores.profit}%</div><span>💰 Profit</span></div>
                            <div className="chart-col"><div className="bar transport" style={{ height: `${aiResult.scores.transport}%` }}>{aiResult.scores.transport}%</div><span>🚚 Transport</span></div>
                            <div className="chart-col"><div className="bar environment" style={{ height: `${aiResult.scores.environment}%` }}>{aiResult.scores.environment}%</div><span>🌿 Environment</span></div>
                          </div>
                        </div>
                      </div>

                      <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
                        <div className="card">
                          <h3 style={{ margin: '0 0 20px 0' }}>Submission Summary</h3>
                          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '20px' }}>
                            <div style={{ width: '45%' }}><div style={{ fontSize: '12px', color: 'var(--text-muted)' }}>🌿 Waste Type</div><div style={{ fontWeight: 500, fontSize: '14px', color: 'var(--text-main)' }}>{aiResult.wasteType}</div></div>
                            <div style={{ width: '45%' }}><div style={{ fontSize: '12px', color: 'var(--text-muted)' }}>⚖️ Quantity</div><div style={{ fontWeight: 500, fontSize: '14px', color: 'var(--text-main)' }}>{aiResult.quantity} {aiResult.unit}</div></div>
                            <div style={{ width: '45%' }}><div style={{ fontSize: '12px', color: 'var(--text-muted)' }}>💧 Moisture</div><div style={{ fontWeight: 500, fontSize: '14px', color: 'var(--text-main)' }}>{aiResult.moisture}%</div></div>
                            <div style={{ width: '45%' }}><div style={{ fontSize: '12px', color: 'var(--text-muted)' }}>⚠️ Contamination</div><div style={{ fontWeight: 500, fontSize: '14px', color: 'var(--text-main)' }}>{aiResult.contamination}</div></div>
                          </div>
                        </div>

                        <div className="card">
                          <h3 style={{ margin: '0 0 20px 0', display: 'flex', alignItems: 'center', gap: '8px' }}><span style={{ color: 'var(--primary)' }}>💡</span> Key Insights</h3>
                          {aiResult.insights.map((insight, idx) => (
                            <div key={idx} className="insight-item">
                              <div className="insight-icon" style={{ width: '30px', height: '30px', fontSize: '14px' }}>{idx === 0 ? '💰' : idx === 1 ? '📈' : '🌿'}</div>
                              <div className="insight-text"><h4 style={{ fontSize: '13px' }}>{insight.title}</h4><p style={{ fontSize: '12px' }}>{insight.desc}</p></div>
                            </div>
                          ))}
                        </div>
                      </div>
                    </div>
                  </>
                )}
              </div>
            )}

            {/* B. FORM VIEW */}
            {activeView === 'submit' && (
              <div className="page-container">
                <div className="subtitle">WASTE SUBMISSION</div>
                <h1>{editingId ? 'Edit Submission' : 'Submit Waste'}</h1>
                <p className="page-desc">{editingId ? 'Update your waste details below.' : 'Provide details about your industrial waste. Our system will analyze the best possible processing options.'}</p>

                <div className="split-layout">
                  <div className="card form-card">
                    <form onSubmit={handleSubmit}>
                      <div className="input-group">
                        <label>🌿 Waste Type *</label>
                        <input 
                          type="text" 
                          name="wasteType" list="waste-suggestions" 
                          placeholder="Enter waste type (e.g., Metal Scrap, Plastic)" 
                          value={formData.wasteType} 
                          onChange={handleChange} 
                          required />
                          <datalist id="waste-suggestions">
                            <option value="Plastic" />
                            <option value="Metal Scrap" />
                            <option value="E-Waste" />
                            <option value="Paper & Cardboard" />
                            <option value="Glass" />
                            <option value="Organic Waste" />
                            <option value="Textiles" />
                            <option value="Rubber" />
                            <option value="Wood" />
                            <option value="Batteries" />
                          </datalist>
                      </div>

                      <div style={{ display: 'flex', gap: '20px' }}>
                        <div className="input-group" style={{ flex: 1 }}>
                          <label>⚖️ Quantity *</label>
                          <div style={{ display: 'flex', gap: '10px' }}>
                            <input type="number" name="quantity" placeholder="Enter quantity" value={formData.quantity} onChange={handleChange} required />
                            <select name="unit" value={formData.unit} onChange={handleChange} style={{ width: '80px' }}>
                              <option value="kg">kg</option>
                              <option value="MT">MT</option>
                            </select>
                          </div>
                        </div>
                        <div className="input-group" style={{ flex: 1 }}>
                          <label>💧 Moisture Content *</label>
                          <input type="number" name="moisture" placeholder="Enter moisture content (%)" value={formData.moisture} onChange={handleChange} required />
                        </div>
                      </div>

                      <div className="input-group">
                        <label>⚠️ Contamination *</label>
                        <select name="contamination" value={formData.contamination} onChange={handleChange} required>
                          <option value="">Select contamination level</option>
                          <option value="Low">Low</option>
                          <option value="Medium">Medium</option>
                          <option value="High">High</option>
                        </select>
                      </div>

                      <div className="input-group">
                        <label>📍 Location *</label>
                        <input type="text" name="location" placeholder="Enter location" value={formData.location} onChange={handleChange} required />
                      </div>

                      <button type="submit" className="btn-primary" disabled={isSubmitting}>
                        {editingId ? '💾 Save Changes ➔' : '✨ Analyze Feasibility ➔'}
                      </button>
                    </form>
                  </div>

                  <div className="card info-card">
                    <h3 style={{ margin: '0 0 20px 0', display: 'flex', alignItems: 'center', gap: '10px' }}>
                      <span style={{ color: 'var(--primary)', fontSize: '24px' }}>🌿</span> Why Submit Waste?
                    </h3>
                    <p style={{ fontSize: '14px', color: 'var(--text-muted)', marginBottom: '30px' }}>Turn your industrial waste into value with sustainable solutions.</p>

                    <div className="insight-item">
                      <div className="insight-icon">⊘</div>
                      <div className="insight-text">
                        <h4>Reduce Environmental Impact</h4>
                        <p>Minimize landfill use and carbon footprint.</p>
                      </div>
                    </div>
                    <div className="insight-item">
                      <div className="insight-icon">💰</div>
                      <div className="insight-text">
                        <h4>Recover Resources</h4>
                        <p>Unlock value from waste through recycling.</p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* C. MY SUBMISSIONS VIEW */}
            {activeView === 'submissions' && (
              <div className="page-container">
                <h1>My Submissions</h1>
                <p className="page-desc">View your submitted waste data. You can edit entries for up to 2 hours after submission.</p>

                <div style={{ marginTop: '30px' }}>
                  {submissions.length === 0 ? (
                    <div className="card"><h3>No submissions found. Submit some waste first!</h3></div>
                  ) : (
                    submissions.map(sub => {
                      const status = getEditStatus(sub.timestamp);
                      return (
                        <div key={sub.id} className="sold-item-card" style={{ cursor: 'default' }}>
                          <div style={{ display: 'flex', gap: '20px', alignItems: 'center' }}>
                            <div style={{ fontSize: '28px', background: 'var(--bg-color)', padding: '12px', borderRadius: '12px' }}>📄</div>
                            <div>
                              <h3 style={{ margin: '0 0 6px 0' }}>{sub.wasteType}</h3>
                              <p style={{ margin: 0, fontSize: '13px', color: 'var(--text-muted)' }}>📍 {sub.location} • 💧 {sub.moisture}% Moisture</p>
                            </div>
                          </div>

                          <div style={{ textAlign: 'right', display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: '8px' }}>
                            <div style={{ fontWeight: 700, fontSize: '18px', color: 'var(--text-main)' }}>
                              {sub.quantity} {sub.unit}
                            </div>

                            <div style={{ display: 'flex', alignItems: 'center', gap: '15px' }}>
                              <span style={{ fontSize: '12px', color: status.editable ? 'var(--primary)' : 'var(--text-muted)', fontWeight: 600 }}>
                                {status.text}
                              </span>

                              {status.editable && (
                                <button
                                  className="btn-outline"
                                  style={{ padding: '6px 16px', fontSize: '13px', width: 'auto' }}
                                  onClick={() => handleEditSubmission(sub)}
                                >
                                  ✏️ Edit
                                </button>
                              )}
                            </div>
                          </div>
                        </div>
                      )
                    })
                  )}
                </div>
              </div>
            )}

            {/* D. SOLD ITEMS VIEW */}
            {/*
            {activeView === 'sold' && (
              <div className="page-container">
                <h1>Previously Sold Items</h1>
                <p className="page-desc">Here is your history of sold waste. Click an item to view its original feasibility report.</p>
                <div style={{ marginTop: '30px' }}>
                  {soldItems.map(item => (
                    <div key={item.id} className="sold-item-card" onClick={() => { setAiResult(item.feasibilityData); setActiveView('dashboard'); }}>
                      <div style={{ display: 'flex', gap: '20px', alignItems: 'center' }}>
                        <div style={{ fontSize: '32px', background: 'var(--bg-color)', padding: '12px', borderRadius: '12px' }}>📦</div>
                        <div><h3 style={{ margin: '0 0 6px 0' }}>{item.wasteType}</h3><p style={{ margin: 0, fontSize: '13px', color: 'var(--text-muted)' }}>Sold on: <strong>{item.date}</strong></p></div>
                      </div>
                      <div style={{ textAlign: 'right' }}>
                        <div style={{ fontWeight: 700, fontSize: '18px', color: 'var(--text-main)', marginBottom: '6px' }}>{item.quantity} {item.unit}</div>
                        <div style={{ fontSize: '13px', color: 'var(--primary)', fontWeight: 600 }}>View Feasibility Report ➔</div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
            */}

            {/* 📍 NEW: E. SETTINGS VIEW */}
            {activeView === 'settings' && (
              <div className="page-container">
                <h1>Settings</h1>
                <p className="page-desc">Manage your account preferences and application settings.</p>

                <div className="card" style={{ maxWidth: '600px' }}>
                  <h3 style={{ borderBottom: '1px solid var(--border)', paddingBottom: '10px', marginBottom: '20px' }}>Profile Information</h3>

                  <div className="input-group">
                    <label>Profile Name</label>
                    <input type="text" value={userName} onChange={(e) => setUserName(e.target.value)} placeholder="Enter your name" />
                    <p style={{ margin: '5px 0 0 0', fontSize: '12px', color: 'var(--text-muted)' }}>This name will be displayed on your dashboard and topbar.</p>
                  </div>

                  {/* EDITABLE EMAIL */}
                  <div className="input-group">
                    <label>Email Address</label>
                    <input
                      type="email"
                      value={userEmail}
                      onChange={(e) => setUserEmail(e.target.value)}
                      placeholder="you@company.com"
                    />
                  </div>

                  {/* COMPANY URL */}
                  <div className="input-group">
                    <label>Company Website URL</label>
                    <input
                      type="url"
                      value={companyUrl}
                      onChange={(e) => setCompanyUrl(e.target.value)}
                      placeholder="https://www.yourcompany.com"
                    />
                  </div>

                  {/* SECURITY / PASSWORD */}
                  <h3 style={{ borderBottom: '1px solid var(--border)', paddingBottom: '10px', marginTop: '40px', marginBottom: '20px' }}>Security</h3>

                  <div className="input-group">
                    <label>Password</label>
                    <div style={{ display: 'flex', gap: '15px' }}>
                      <input
                        type="password"
                        value="********"
                        readOnly
                        style={{ flex: 1, background: 'var(--bg-color)', color: 'var(--text-muted)', cursor: 'not-allowed' }}
                      />
                      <button
                        type="button"
                        className="btn-outline"
                        style={{ width: 'auto', padding: '0 20px' }}
                        onClick={() => alert("A password reset link has been sent to your email!")}
                      >
                        Change Password
                      </button>
                    </div>
                  </div>

                  <h3 style={{ borderBottom: '1px solid var(--border)', paddingBottom: '10px', marginTop: '40px', marginBottom: '20px' }}>App Preferences</h3>

                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
                    <div>
                      <h4 style={{ margin: 0 }}>Theme Preference</h4>
                      <p style={{ margin: 0, fontSize: '13px', color: 'var(--text-muted)' }}>Choose light or dark mode.</p>
                    </div>
                    <select 
                      className="btn-outline" 
                      value={theme}
                      onChange={(e) => setTheme(e.target.value)}
                      style={{ width: '130px', padding: '8px', cursor: 'pointer', outline: 'none' }}
                    >
                      <option value="dark">🌙 Dark Mode</option>
                      <option value="light">☀️ Light Mode</option>
                    </select>
                  </div>

                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <div>
                      <h4 style={{ margin: 0 }}>Email Notifications</h4>
                      <p style={{ margin: 0, fontSize: '13px', color: 'var(--text-muted)' }}>Receive alerts when buyers match your waste.</p>
                    </div>
                    <button className="btn-primary" style={{ width: '100px' }}>Enabled</button>
                  </div>
                </div>
              </div>
            )}

            {/* F. ABOUT THE PROJECT VIEW */}
            {activeView === 'about' && (
              <div className="page-container">
                <div style={{ marginBottom: '25px' }}>
                  <h1 style={{ marginBottom: '6px' }}>About the Project</h1>
                  <p className="page-desc" style={{ margin: 0 }}>Meet the passionate engineering team behind WASTEX.</p>
                </div>
                

                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '24px' }}>
                  
                  {/* 4. Manoj */}
                  <div className="card" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', padding: '28px 22px' }}>
                    <div style={{ position: 'relative', marginBottom: '16px' }}>
                      <img 
                        src="/team/manoj.png" 
                        alt="Manoj N" 
                        style={{ width: '130px', height: '150px', objectFit: 'cover', borderRadius: '16px', border: '3px solid var(--primary)', display: 'block', boxShadow: '0 8px 20px rgba(0,0,0,0.25)' }} 
                      />
                      <div style={{ position: 'absolute', bottom: '6px', right: '6px', width: '14px', height: '14px', borderRadius: '50%', background: '#22c55e', border: '2px solid var(--bg-card, #1e293b)' }} title="Active Contributor" />
                    </div>
                    <h3 style={{ margin: '0 0 6px 0', fontSize: '19px', fontWeight: '700' }}>Manoj N</h3>
                    <div style={{ fontSize: '12px', fontWeight: '700', color: 'var(--primary)', textTransform: 'uppercase', letterSpacing: '0.5px', marginBottom: '14px', background: 'var(--primary-light)', padding: '4px 12px', borderRadius: '20px' }}>
                      AI & Feasibility
                    </div>
                    <a 
                      href="https://www.linkedin.com/in/manoj-navaneethakrishnan-229576327/" 
                      target="_blank" 
                      rel="noopener noreferrer"
                      style={{ display: 'inline-flex', alignItems: 'center', justifyContent: 'center', gap: '8px', width: '100%', padding: '9px 14px', background: '#0a66c2', color: '#ffffff', borderRadius: '8px', fontSize: '13px', fontWeight: '600', textDecoration: 'none', marginBottom: '18px', boxSizing: 'border-box' }}
                    >
                      <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/></svg>
                      LinkedIn Profile
                    </a>
                    <div style={{ fontSize: '12.5px', color: 'var(--text-muted)', textAlign: 'left', width: '100%', borderTop: '1px solid var(--border)', paddingTop: '14px', flexGrow: 1 }}>
                      <ul style={{ paddingLeft: '18px', margin: 0, display: 'flex', flexDirection: 'column', gap: '6px', lineHeight: '1.45' }}>
                        <li>Owns AI & feasibility engine</li>
                        <li>Identifies plausible recovered resources & pathways</li>
                        <li>Assesses technical & economic feasibility factors</li>
                        <li>Explains feasibility assumptions and validation rationales</li>
                      </ul>
                    </div>
                  </div>
                  {/* 1. Krishna Chetan */}
                  <div className="card" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', padding: '28px 22px' }}>
                    <div style={{ position: 'relative', marginBottom: '16px' }}>
                      <img 
                        src="/team/krishna.png" 
                        alt="P Krishna Chetan" 
                        style={{ width: '130px', height: '150px', objectFit: 'cover', borderRadius: '16px', border: '3px solid var(--primary)', display: 'block', boxShadow: '0 8px 20px rgba(0,0,0,0.25)' }} 
                      />
                      <div style={{ position: 'absolute', bottom: '6px', right: '6px', width: '14px', height: '14px', borderRadius: '50%', background: '#22c55e', border: '2px solid var(--bg-card, #1e293b)' }} title="Active Contributor" />
                    </div>
                    <h3 style={{ margin: '0 0 6px 0', fontSize: '19px', fontWeight: '700' }}>P Krishna Chetan</h3>
                    <div style={{ fontSize: '12px', fontWeight: '700', color: 'var(--primary)', textTransform: 'uppercase', letterSpacing: '0.5px', marginBottom: '14px', background: 'var(--primary-light)', padding: '4px 12px', borderRadius: '20px' }}>
                      Knowledge & Data
                    </div>
                    <a 
                      href="https://linkedin.com/in/paidimarri-krishna-chetan" 
                      target="_blank" 
                      rel="noopener noreferrer"
                      style={{ display: 'inline-flex', alignItems: 'center', justifyContent: 'center', gap: '8px', width: '100%', padding: '9px 14px', background: '#0a66c2', color: '#ffffff', borderRadius: '8px', fontSize: '13px', fontWeight: '600', textDecoration: 'none', marginBottom: '18px', boxSizing: 'border-box' }}
                    >
                      <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/></svg>
                      LinkedIn Profile
                    </a>
                    <div style={{ fontSize: '12.5px', color: 'var(--text-muted)', textAlign: 'left', width: '100%', borderTop: '1px solid var(--border)', paddingTop: '14px', flexGrow: 1 }}>
                      <ul style={{ paddingLeft: '18px', margin: 0, display: 'flex', flexDirection: 'column', gap: '6px', lineHeight: '1.45' }}>
                        <li>Owns knowledge & data repository</li>
                        <li>Researches waste types, physical/chemical properties & contamination</li>
                        <li>Creates structured demo records for recovery pathways</li>
                        <li>Maintains waste → process → resource → industry relationships</li>
                      </ul>
                    </div>
                  </div>

                  {/* 2. Aravind */}
                  <div className="card" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', padding: '28px 22px' }}>
                    <div style={{ position: 'relative', marginBottom: '16px' }}>
                      <img 
                        src="/team/aravind.png" 
                        alt="Aravint K R" 
                        style={{ width: '130px', height: '150px', objectFit: 'cover', borderRadius: '16px', border: '3px solid var(--primary)', display: 'block', boxShadow: '0 8px 20px rgba(0,0,0,0.25)' }} 
                      />
                      <div style={{ position: 'absolute', bottom: '6px', right: '6px', width: '14px', height: '14px', borderRadius: '50%', background: '#22c55e', border: '2px solid var(--bg-card, #1e293b)' }} title="Active Contributor" />
                    </div>
                    <h3 style={{ margin: '0 0 6px 0', fontSize: '19px', fontWeight: '700' }}>Aravint K R</h3>
                    <div style={{ fontSize: '12px', fontWeight: '700', color: 'var(--primary)', textTransform: 'uppercase', letterSpacing: '0.5px', marginBottom: '14px', background: 'var(--primary-light)', padding: '4px 12px', borderRadius: '20px' }}>
                      Dynamic Matching & Evaluation
                    </div>
                    <a 
                      href="https://www.linkedin.com/in/aravint-k-r" 
                      target="_blank" 
                      rel="noopener noreferrer"
                      style={{ display: 'inline-flex', alignItems: 'center', justifyContent: 'center', gap: '8px', width: '100%', padding: '9px 14px', background: '#0a66c2', color: '#ffffff', borderRadius: '8px', fontSize: '13px', fontWeight: '600', textDecoration: 'none', marginBottom: '18px', boxSizing: 'border-box' }}
                    >
                      <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/></svg>
                      LinkedIn Profile
                    </a>
                    <div style={{ fontSize: '12.5px', color: 'var(--text-muted)', textAlign: 'left', width: '100%', borderTop: '1px solid var(--border)', paddingTop: '14px', flexGrow: 1 }}>
                      <ul style={{ paddingLeft: '18px', margin: 0, display: 'flex', flexDirection: 'column', gap: '6px', lineHeight: '1.45' }}>
                        <li>Owns dynamic industry matching & evaluation engine</li>
                        <li>Discovers industries near waste generator location</li>
                        <li>Calculates 6-parameter compatibility scores (30/20/20/15/10/5)</li>
                        <li>Delivers explainable ranked buyer recommendations</li>
                      </ul>
                    </div>
                  </div>

                  {/* 3. Vishal */}
                  <div className="card" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', padding: '28px 22px' }}>
                    <div style={{ position: 'relative', marginBottom: '16px' }}>
                      <img 
                        src="/team/vishal.png" 
                        alt="Vishal V S" 
                        style={{ width: '130px', height: '150px', objectFit: 'cover', borderRadius: '16px', border: '3px solid var(--primary)', display: 'block', boxShadow: '0 8px 20px rgba(0,0,0,0.25)' }} 
                      />
                      <div style={{ position: 'absolute', bottom: '6px', right: '6px', width: '14px', height: '14px', borderRadius: '50%', background: '#22c55e', border: '2px solid var(--bg-card, #1e293b)' }} title="Active Contributor" />
                    </div>
                    <h3 style={{ margin: '0 0 6px 0', fontSize: '19px', fontWeight: '700' }}>Vishal V S</h3>
                    <div style={{ fontSize: '12px', fontWeight: '700', color: 'var(--primary)', textTransform: 'uppercase', letterSpacing: '0.5px', marginBottom: '14px', background: 'var(--primary-light)', padding: '4px 12px', borderRadius: '20px' }}>
                      Backend, Database & Integration
                    </div>
                    <a 
                      href="https://www.linkedin.com/in/vishal-v-s-87891a321/" 
                      target="_blank" 
                      rel="noopener noreferrer"
                      style={{ display: 'inline-flex', alignItems: 'center', justifyContent: 'center', gap: '8px', width: '100%', padding: '9px 14px', background: '#0a66c2', color: '#ffffff', borderRadius: '8px', fontSize: '13px', fontWeight: '600', textDecoration: 'none', marginBottom: '18px', boxSizing: 'border-box' }}
                    >
                      <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/></svg>
                      LinkedIn Profile
                    </a>
                    <div style={{ fontSize: '12.5px', color: 'var(--text-muted)', textAlign: 'left', width: '100%', borderTop: '1px solid var(--border)', paddingTop: '14px', flexGrow: 1 }}>
                      <ul style={{ paddingLeft: '18px', margin: 0, display: 'flex', flexDirection: 'column', gap: '6px', lineHeight: '1.45' }}>
                        <li>Owns FastAPI backend, database & infrastructure</li>
                        <li>Builds authentication, waste submission & matching APIs</li>
                        <li>Orchestrates communication between AI, Knowledge, and Frontend</li>
                        <li>Manages database schema, migrations, error handling & logging</li>
                      </ul>
                    </div>
                  </div>

                  

                  {/* 5. Sree Sai */}
                  <div className="card" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', padding: '28px 22px' }}>
                    <div style={{ position: 'relative', marginBottom: '16px' }}>
                      <img 
                        src="/team/sreesai.png" 
                        alt="Veda Sree Sai" 
                        style={{ width: '130px', height: '150px', objectFit: 'cover', borderRadius: '16px', border: '3px solid var(--primary)', display: 'block', boxShadow: '0 8px 20px rgba(0,0,0,0.25)' }} 
                      />
                      <div style={{ position: 'absolute', bottom: '6px', right: '6px', width: '14px', height: '14px', borderRadius: '50%', background: '#22c55e', border: '2px solid var(--bg-card, #1e293b)' }} title="Active Contributor" />
                    </div>
                    <h3 style={{ margin: '0 0 6px 0', fontSize: '19px', fontWeight: '700' }}>Veda Sree Sai</h3>
                    <div style={{ fontSize: '12px', fontWeight: '700', color: 'var(--primary)', textTransform: 'uppercase', letterSpacing: '0.5px', marginBottom: '14px', background: 'var(--primary-light)', padding: '4px 12px', borderRadius: '20px' }}>
                      Frontend / UI
                    </div>
                    <a 
                      href="https://www.linkedin.com/in/veda-sree-sai-613171345" 
                      target="_blank" 
                      rel="noopener noreferrer"
                      style={{ display: 'inline-flex', alignItems: 'center', justifyContent: 'center', gap: '8px', width: '100%', padding: '9px 14px', background: '#0a66c2', color: '#ffffff', borderRadius: '8px', fontSize: '13px', fontWeight: '600', textDecoration: 'none', marginBottom: '18px', boxSizing: 'border-box' }}
                    >
                      <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/></svg>
                      LinkedIn Profile
                    </a>
                    <div style={{ fontSize: '12.5px', color: 'var(--text-muted)', textAlign: 'left', width: '100%', borderTop: '1px solid var(--border)', paddingTop: '14px', flexGrow: 1 }}>
                      <ul style={{ paddingLeft: '18px', margin: 0, display: 'flex', flexDirection: 'column', gap: '6px', lineHeight: '1.45' }}>
                        <li>Owns Vite React frontend and user experience</li>
                        <li>Builds interactive dashboard, waste forms & feasibility reporting</li>
                        <li>Visualizes logistics routes, dynamic impact trends & scorecards</li>
                        <li>Ensures intuitive, accessible UI for industrial users</li>
                      </ul>
                    </div>
                  </div>

                </div>
              </div>
            )}

          </div>
        </>
      )}
    </div>
  )
}

export default App



