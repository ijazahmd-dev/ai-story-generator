import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './index.css';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api';


function App() {
  const [characters, setCharacters] = useState([]);
  const [selectedCharId, setSelectedCharId] = useState('');
  
  // Create Character Form State
  const [name, setName] = useState('');
  const [details, setDetails] = useState('');
  const [isCreating, setIsCreating] = useState(false);
  
  // Story State
  const [story, setStory] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);

  // Fetch Characters
  const fetchCharacters = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/characters`);
      setCharacters(response.data || []);
    } catch (error) {
      console.error("Error fetching characters:", error);
    }
  };

  useEffect(() => {
    fetchCharacters();
  }, []);

  // Handle Create Character
  const handleCreateCharacter = async (e) => {
    e.preventDefault();
    if (!name || !details) return;
    
    setIsCreating(true);
    try {
      await axios.post(`${API_BASE_URL}/create_character`, {
        name,
        details
      });
      setName('');
      setDetails('');
      fetchCharacters(); // Refresh list
    } catch (error) {
      console.error("Error creating character:", error);
      alert("Failed to create character");
    } finally {
      setIsCreating(false);
    }
  };

  // Handle Generate Story
  const handleGenerateStory = async () => {
    if (!selectedCharId) return;
    
    setIsGenerating(true);
    setStory(''); // clear previous
    try {
      const response = await axios.post(`${API_BASE_URL}/generate_story`, {
        character_id: selectedCharId
      });
      setStory(response.data.story);
    } catch (error) {
      const detail = error.response?.data?.detail || "Failed to generate story. Please try again.";
      setStory(`⚠️ ${detail}`);
    } finally {
      setIsGenerating(false);
    }
  };

  return (
    <div className="container">
      <div className="bento-grid">
        
        {/* BLOCK 1: HEADER */}
        <div className="bento-card header-card">
          <div>
            <h1>StoryWeaver AI</h1>
            <p>Generate intricate tales instantly</p>
          </div>
          <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="var(--accent-1)" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round"><path d="M12 2v20"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
        </div>

        {/* BLOCK 2: CREATE CHARACTER */}
        <div className="bento-card form-card">
          <h2>Create Entity</h2>
          <form onSubmit={handleCreateCharacter} style={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
            <div className="form-group">
              <label>Identifier (Name)</label>
              <input 
                type="text" 
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Subject-X99" 
                required 
              />
            </div>
            <div className="form-group" style={{ flexGrow: 1 }}>
              <label>Parameters (Details)</label>
              <textarea 
                value={details}
                onChange={(e) => setDetails(e.target.value)}
                placeholder="A rogue AI operating outside the main grid..." 
                required 
              />
            </div>
            <button type="submit" className="btn" disabled={isCreating}>
              {isCreating ? <div className="loading-spinner"></div> : "Initialize"}
            </button>
          </form>
        </div>

        {/* BLOCK 3: SELECT & GENERATE */}
        <div className="bento-card selector-card">
          <h2>Deploy Story Protocol</h2>
          <div className="selector-flex">
            <div className="form-group">
              <label>Target Entity</label>
              <select 
                value={selectedCharId} 
                onChange={(e) => setSelectedCharId(e.target.value)}
              >
                <option value="" disabled>-- Select Database Entry --</option>
                {characters.map(char => (
                  <option key={char.id} value={char.id}>
                    {char.name}
                  </option>
                ))}
              </select>
            </div>
            <button 
              className="btn" 
              onClick={handleGenerateStory}
              disabled={!selectedCharId || isGenerating}
            >
              {isGenerating ? <div className="loading-spinner"></div> : "Execute"}
            </button>
          </div>
        </div>

        {/* BLOCK 4: OUTPUT CANVAS */}
        <div className="bento-card story-card">
          {story ? (
            <div className="story-result">
              {story}
            </div>
          ) : (
            <div className="placeholder-text">
              {isGenerating ? <div className="loading-spinner"></div> : "Awaiting Execution..."}
            </div>
          )}
        </div>

      </div>
    </div>
  );
}

export default App;
