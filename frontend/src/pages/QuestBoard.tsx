import { useEffect, useState } from "react";
import { getCategories, getQuests, logQuest } from "../api/client";
import type { Category, Quest } from "../api/client";

export default function QuestBoard() {
  const [categories, setCategories] = useState<Category[]>([]);
  const [quests, setQuests] = useState<Quest[]>([]);
  const [done, setDone] = useState<Set<number>>(new Set());
  const [loading, setLoading] = useState(true);
  const today = new Date().toISOString().split("T")[0];

  useEffect(() => {
    Promise.all([getCategories(), getQuests()])
      .then(([cats, qs]) => {
        setCategories(cats);
        setQuests(qs);
      })
      .finally(() => setLoading(false));
  }, []);

  const complete = async (quest: Quest) => {
    let amount: number | undefined = undefined;
    if (quest.is_variable) {
      const input = window.prompt(`Enter amount for "${quest.name}":`);
      if (input === null) return; // cancelled
      amount = Number(input) || 0;
    }
    await logQuest(quest.id, today, amount);
    setDone((prev) => new Set(prev).add(quest.id));
  };

  if (loading) return <div className="page-center">Loading quest board...</div>;

  return (
    <div className="page">
      <h1>Today's Quests</h1>
      {categories.map((cat) => (
        <div key={cat.id} className="quest-category">
          <h2 className="section-title">{cat.flavor_name}</h2>
          {quests
            .filter((q) => q.category_id === cat.id)
            .map((q) => {
              const isDone = done.has(q.id);
              const rewardLabel = q.is_coins ? "Coins" : `${q.attribute} +${q.points}`;
              return (
                <button
                  key={q.id}
                  className={`quest-item ${isDone ? "quest-done" : ""}`}
                  disabled={isDone}
                  onClick={() => complete(q)}
                >
                  <div className="quest-item-top">
                    <span className="quest-name">{q.name}</span>
                    <span className="quest-reward">{rewardLabel}</span>
                  </div>
                  <div className="quest-desc">{q.description}</div>
                </button>
              );
            })}
        </div>
      ))}
    </div>
  );
}
