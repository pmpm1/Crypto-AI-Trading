import React from 'react';
import ReactDOM from 'react-dom/client';
import { BrowserRouter, NavLink, Route, Routes } from 'react-router-dom';
import { Disclaimer } from './components/Disclaimer';
import { CoinDetail } from './pages/CoinDetail';
import { Dashboard } from './pages/Dashboard';
import { News } from './pages/News';
import { PaperTrading } from './pages/PaperTrading';
import { Settings } from './pages/Settings';
import { Signals } from './pages/Signals';
import './styles.css';

function App() {
  return <BrowserRouter><div className="app"><aside><h2>Crypto AI</h2><nav><NavLink to="/">Dashboard</NavLink><NavLink to="/news">News</NavLink><NavLink to="/signals">Signals</NavLink><NavLink to="/paper-trading">Paper Trading</NavLink><NavLink to="/settings">Settings</NavLink></nav></aside><main><Disclaimer /><Routes><Route path="/" element={<Dashboard />} /><Route path="/coins/:symbol" element={<CoinDetail />} /><Route path="/news" element={<News />} /><Route path="/signals" element={<Signals />} /><Route path="/paper-trading" element={<PaperTrading />} /><Route path="/settings" element={<Settings />} /></Routes></main></div></BrowserRouter>;
}

ReactDOM.createRoot(document.getElementById('root')!).render(<React.StrictMode><App /></React.StrictMode>);
