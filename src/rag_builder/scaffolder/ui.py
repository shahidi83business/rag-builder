def get_ui_template() -> str:
    """بازگرداندن سورس کدهای رابط کاربری تک‌صفحه‌ای React و Tailwind."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>RAG Builder Studio</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
  <script src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
</head>
<body class="bg-slate-950 text-slate-100 min-h-screen">
  <div id="root"></div>
  <script type="text/babel">
    function App() {
      const [query, setQuery] = React.useState("");
      const [response, setResponse] = React.useState(null);
      const [loading, setLoading] = React.useState(false);
      const [config, setConfig] = React.useState(null);

      React.useEffect(() => {
        fetch("/health")
          .then(res => res.json())
          .then(data => setConfig(data.config))
          .catch(err => console.error(err));
      }, []);

      const handleSearch = async () => {
        if (!query.trim()) return;
        setLoading(true);
        try {
          const res = await fetch("/query", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ query: query, top_k: 5 })
          });
          const data = await res.json();
          setResponse(data);
        } catch (err) {
          console.error(err);
        } finally {
          setLoading(false);
        }
      };

      return (
        <div className="flex h-screen">
          <aside className="w-64 bg-slate-900 border-r border-slate-800 p-6 flex flex-col justify-between">
            <div>
              <h1 className="text-lg font-bold text-white mb-6">RAG Studio</h1>
              <div className="px-3 py-2 bg-indigo-600 rounded text-sm text-white">Query Studio</div>
            </div>
            {config && (
              <div className="text-xs text-slate-500 pt-4 border-t border-slate-800">
                <div>Mode: <span className="text-slate-300">{config.infrastructure_mode || "local"}</span></div>
                <div>Store: <span className="text-slate-300">{config.vector_db}</span></div>
                <div>Chunking: <span className="text-slate-300">{config.chunking}</span></div>
              </div>
            )}
          </aside>
          <main className="flex-1 overflow-y-auto p-8">
            <div className="max-w-3xl mx-auto space-y-6">
              <h2 className="text-2xl font-bold">Query Studio</h2>
              <div className="flex gap-3">
                <input
                  type="text"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="Ask a question..."
                  className="flex-1 bg-slate-900 border border-slate-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500"
                />
                <button
                  onClick={handleSearch}
                  disabled={loading}
                  className="bg-indigo-600 hover:bg-indigo-500 px-6 py-3 rounded-xl font-medium transition"
                >
                  {loading ? "Searching..." : "Search"}
                </button>
              </div>
              {response && (
                <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-3">
                  <h3 className="text-sm font-semibold text-slate-400">Response</h3>
                  <p className="text-slate-200">{response.response}</p>
                </div>
              )}
            </div>
          </main>
        </div>
      );
    }
    ReactDOM.createRoot(document.getElementById("root")).render(<App />);
  </script>
</body>
</html>
"""