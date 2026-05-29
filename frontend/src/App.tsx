import { NavLink, Route, Routes } from "react-router-dom";
import { Crypto } from "./pages/Crypto";
import { MarketIntelligence } from "./pages/MarketIntelligence";
import { PaperTrading } from "./pages/PaperTrading";
import { Placeholder } from "./pages/Placeholder";
import { StockDetail } from "./pages/StockDetail";
import { Stocks } from "./pages/Stocks";

const tabs = [["/", "Crypto"], ["/stocks", "Stocks"], ["/news", "News"], ["/signals", "Signals"], ["/market-intelligence", "Market Intelligence"], ["/paper-trading", "Paper Trading"], ["/settings", "Settings"]];

export function App() {
  return <><nav>{tabs.map(([to, label]) => <NavLink key={to} to={to} end={to === "/"}>{label}</NavLink>)}</nav><Routes><Route path="/" element={<Crypto />} /><Route path="/stocks" element={<Stocks />} /><Route path="/stocks/:symbol" element={<StockDetail />} /><Route path="/market-intelligence" element={<MarketIntelligence />} /><Route path="/paper-trading" element={<PaperTrading />} /><Route path="/news" element={<Placeholder title="News" />} /><Route path="/signals" element={<Placeholder title="Signals" />} /><Route path="/settings" element={<Placeholder title="Settings" />} /></Routes></>;
}
