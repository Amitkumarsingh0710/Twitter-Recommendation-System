import React from 'react';

const About = () => {
  return (
    <div className="min-h-screen bg-gray-50 py-12 px-6 md:px-20">
      <div className="max-w-4xl mx-auto bg-white shadow-lg rounded-xl p-8">
        <h1 className="text-3xl font-bold text-center text-blue-600 mb-6">About TweetSense</h1>
        
        <p className="text-gray-700 mb-4">
          Welcome to <strong>TweetSense</strong>, your intelligent sentiment-based recommendation system built for the fast-paced world of Twitter. We help users understand and act on the emotional tone of tweets using advanced technologies.
        </p>

        <h2 className="text-2xl font-semibold text-blue-500 mt-6 mb-2">🔍 What We Do</h2>
        <p className="text-gray-700 mb-4">
          TweetSense analyzes Twitter posts using Machine Learning models to classify their sentiment as:
        </p>
        <ul className="list-disc list-inside text-gray-700 mb-4">
          <li>😊 Positive</li>
          <li>😐 Neutral</li>
          <li>😠 Negative</li>
        </ul>
        <p className="text-gray-700 mb-4">
          Then we use a powerful <strong>graph database</strong> to map relationships between users, topics, and sentiment trends. This helps us generate smart, personalized recommendations for each user.
        </p>

        <h2 className="text-2xl font-semibold text-blue-500 mt-6 mb-2">💡 Why It Matters</h2>
        <p className="text-gray-700 mb-4">
          In a world full of content, TweetSense helps filter what really matters to you emotionally and contextually. Whether you're a brand, researcher, or user, we offer insight into public sentiment and trending opinions.
        </p>

        <h2 className="text-2xl font-semibold text-blue-500 mt-6 mb-2">🚀 Tech Stack</h2>
        <ul className="list-disc list-inside text-gray-700 mb-4">
          <li>⚛️ React (Frontend)</li>
          <li>🐍 Flask (Backend)</li>
          <li>🧠 ML Models (for sentiment analysis)</li>
          <li>🌐 Neo4j (Graph database)</li>
          <li>🍪 JWT Cookies (for secure login)</li>
        </ul>

        <h2 className="text-2xl font-semibold text-blue-500 mt-6 mb-2">👥 Meet the Team</h2>
        <p className="text-gray-700 mb-4">
          We're a team of developers and data enthusiasts passionate about using machine learning, graph theory, and beautiful UI to create meaningful digital experiences.
        </p>

        <div className="text-center mt-8">
          <p className="text-gray-500 text-sm">© 2025 TweetSense. All rights reserved.</p>
        </div>
      </div>
    </div>
  );
};

export default About;

