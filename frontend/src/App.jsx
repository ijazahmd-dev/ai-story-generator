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
  const [notification, setNotification] = useState('');
  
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
      
      setNotification('Character added successfully! You can now generate a story with this character.');
      setTimeout(() => setNotification(''), 5000);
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
    <div className="app-container">
      
      {/* SECTION 1: HERO HEADER */}
      <header className="hero-header">
        <h1>StoryWeaver</h1>
        <p>A tool for generating elegant, intricate tales instantly.</p>
      </header>

      {/* SECTION 2: CREATE CHARACTER */}
      <section className="section-wrapper alt-bg">
        <div className="section-content">
          <h2 className="section-title">Create Character</h2>
          <form onSubmit={handleCreateCharacter}>
            <div className="form-group">
              <label>Character Name</label>
              <input 
                type="text" 
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="e.g. Eleanor Vance" 
                required 
              />
            </div>
            <div className="form-group">
              <label>Character Details</label>
              <textarea 
                value={details}
                onChange={(e) => setDetails(e.target.value)}
                placeholder="e.g. A young scholar who discovers a hidden library..." 
                required 
              />
            </div>
            <button type="submit" className="btn" disabled={isCreating}>
              {isCreating ? <div className="loading-spinner"></div> : "Create"}
            </button>
            {notification && <div className="notification-toast">{notification}</div>}
          </form>
        </div>
      </section>

      {/* SECTION 3: GENERATE STORY (SELECTOR) */}
      <section className="section-wrapper">
        <div className="section-content">
          <h2 className="section-title">Generate Story</h2>
          <div className="selector-flex">
            <div className="form-group">
              <label>Select Character</label>
              <select 
                value={selectedCharId} 
                onChange={(e) => setSelectedCharId(e.target.value)}
              >
                <option value="" disabled>-- Select a Character --</option>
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
              {isGenerating ? <div className="loading-spinner"></div> : "Generate"}
            </button>
          </div>
        </div>
      </section>

      {/* SECTION 4: THE CANVAS */}
      <article className="section-wrapper canvas-section">
        <div className="section-content">
          {story ? (
            <div className="story-result">
              {story}
            </div>
          ) : (
            <div className="placeholder-text">
              {isGenerating ? <div className="loading-spinner dark"></div> : "Your generated story will appear here."}
            </div>
          )}
        </div>
      </article>

    </div>
  );
}

export default App;
