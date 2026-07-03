import { useEffect, useState } from "react";
import { getPlayer } from "../api/client";
import type { Player } from "../api/client";

const ATTRS: (keyof Player)[] = ["HP", "MP", "STR", "VIT", "AGI", "INT", "CHA", "LUK"];

const ATTR_COLORS: Record<string, string> = {
  HP: "#ef4444",
  MP: "#3b82f6",
  STR: "#f97316",
  VIT: "#22c55e",
  AGI: "#eab308",
  INT: "#8b5cf6",
  CHA: "#ec4899",
  LUK: "#14b8a6",
};

export default function Dashboard() {
  const [player, setPlayer] = useState<Player | null>(null);
  const [loading, setLoading] = useState(true);

  const load = () => getPlayer().then(setPlayer).finally(() => setLoading(false));

  useEffect(() => {
    load();
  }, []);

  if (loading) return <div className="page-center">Loading...</div>;
  if (!player) return <div className="page-center">Couldn't reach the backend.</div>;

  const xpForLevel = (player.level - 1) ** 2 * 50;
  const xpForNext = player.level ** 2 * 50;
  const progress = Math.min(
    100,
    ((player.total_xp - xpForLevel) / (xpForNext - xpForLevel)) * 100
  );

  return (
    <div className="page">
      <div className="player-header">
        <h1>{player.name}</h1>
        <div className="level-badge">Lv. {player.level}</div>
      </div>

      <div className="xp-bar-track">
        <div className="xp-bar-fill" style={{ width: `${progress}%` }} />
      </div>
      <p className="xp-label">{player.total_xp} XP</p>

      <div className="coins-row">💰 {player.coins} Coins</div>

      <h2 className="section-title">Attributes</h2>
      <div className="stat-grid">
        {ATTRS.map((attr) => (
          <div key={attr} className="stat-card" style={{ borderColor: ATTR_COLORS[attr] }}>
            <div className="stat-name" style={{ color: ATTR_COLORS[attr] }}>
              {attr}
            </div>
            <div className="stat-value">{player[attr]}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
