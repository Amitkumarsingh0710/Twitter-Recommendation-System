// components/ProtectedRoute.jsx
import React, { useEffect, useState } from 'react';
import { Navigate } from 'react-router-dom';

const ProtectedRoute = ({ children }) => {
  const [authorized, setAuthorized] = useState(null);

  useEffect(() => {
    const verifyToken = async () => {
      try {
        const res = await fetch('http://localhost:5000/home-data', {
          method: 'GET',
          credentials: 'include', // Send cookie
        });

        if (res.ok) {
          setAuthorized(true);
        } else {
          setAuthorized(false);
        }
      } catch {
        setAuthorized(false);
      }
    };

    verifyToken();
  }, []);

  if (authorized === null) return <div>Loading...</div>;
  if (!authorized) return <Navigate to="/login" replace />;

  return children;
};

export default ProtectedRoute;
