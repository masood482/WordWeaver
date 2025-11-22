import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import { RecoilRoot } from "recoil";
import StoryList from "./components/StoryList";
import StoryDetail from "./components/StoryDetail";
import ChapterList from "./components/ChapterList";
import ChapterContent from "./components/ChapterContent";
import FileUpload from "./components/FileUpload";
// import "./output.css";
import "./index.css";
import ErrorBoundary from "./components/ErrorBoundary";

function App() {
  return (
    <RecoilRoot>
      <ErrorBoundary>
        <Router>
          <div className="min-h-screen bg-gray-100">
            <nav className="bg-white shadow-sm">
              <div className="container mx-auto px-4 py-4">
                <div className="flex justify-between items-center">
                  <h1 className="text-2xl font-bold text-blue-600">
                    WordWeaver
                  </h1>
                  <div className="flex gap-4">
                    <a href="/" className="text-gray-600 hover:text-blue-600">
                      Stories
                    </a>
                    <a
                      href="/upload"
                      className="text-gray-600 hover:text-blue-600"
                    >
                      Upload
                    </a>
                  </div>
                </div>
              </div>
            </nav>

            <Routes>
              <Route path="/" element={<StoryList />} />
              <Route path="/upload" element={<FileUpload />} />
              <Route path="/stories/:id" element={<StoryDetail />} />
              <Route path="/stories/:id/chapters" element={<ChapterList />} />
              <Route path="/chapters/:id" element={<ChapterContent />} />
            </Routes>
          </div>
        </Router>
      </ErrorBoundary>
    </RecoilRoot>
  );
}

export default App;
