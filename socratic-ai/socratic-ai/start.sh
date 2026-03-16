#!/bin/bash
# SocraticAI — Startup Script
# Launches all 3 A2A remote agents + the main tutor orchestrator

set -e

echo "=============================================="
echo "  SocraticAI — Multi-Agent Live Vision Tutor  "
echo "=============================================="
echo ""

# Cleanup on exit
cleanup() {
    echo ""
    echo "Shutting down agents..."
    kill $RESEARCH_PID $QUIZ_PID $ANALOGY_PID 2>/dev/null
    exit 0
}
trap cleanup SIGINT SIGTERM

# Start A2A remote agents in background
echo "🔬 Starting Research Agent on port 10001..."
python -m agents.research_agent.server &
RESEARCH_PID=$!
sleep 2

echo "🧠 Starting Quiz Master Agent on port 10002..."
python -m agents.quiz_agent.server &
QUIZ_PID=$!
sleep 2

echo "💡 Starting Analogy Engine Agent on port 10003..."
python -m agents.analogy_agent.server &
ANALOGY_PID=$!
sleep 2

echo ""
echo "✅ All A2A agents running!"
echo "   Research Agent:  http://localhost:10001"
echo "   Quiz Agent:      http://localhost:10002"
echo "   Analogy Agent:   http://localhost:10003"
echo ""
echo "🎓 Starting Tutor Orchestrator (Live API + Web UI)..."
echo "   ➤ Open http://localhost:8000 in your browser"
echo "   ➤ Select 'tutor_orchestrator' from the dropdown"
echo "   ➤ Enable camera + microphone"
echo "   ➤ Hold up a textbook and start talking!"
echo ""

# Start the main ADK web UI (this blocks and serves the frontend)
adk web app

# Wait for background processes
wait
