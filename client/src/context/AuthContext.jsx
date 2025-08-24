// client/src/context/AuthContext.jsx
import { createContext, useContext, useState, useEffect } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

const AuthContext = createContext();

export const useAuth = () => useContext(AuthContext);

export const AuthProvider = ({ children }) => {
  const [currentUser, setCurrentUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const token = localStorage.getItem('token');
    if (token) {
      axios.get('http://localhost:8000/users/me', {
        headers: { Authorization: `Bearer ${token}` }
      }).then(response => {
        setCurrentUser(response.data);
      }).catch(() => {
        localStorage.removeItem('token');
      }).finally(() => {
        setLoading(false);
      });
    } else {
      setLoading(false);
    }
  }, []);

  const register = async (username, email, password) => {
    try {
      const response = await axios.post('http://localhost:8000/register', {
        username, email, password
      });
      return response.data;
    } catch (error) {
      if (error.response && error.response.data && error.response.data.detail) {
        throw error.response.data.detail;
      } else if (error.message) {
        throw error.message;
      } else {
        throw 'Registration failed';
      }
    }
  };

  const login = async (username, password) => {
    try {
      const response = await axios.post('http://localhost:8000/token', {
        username, password
      });
      
      const token = response.data.access_token;
      localStorage.setItem('token', token);
      
      const userResponse = await axios.get('http://localhost:8000/users/me', {
        headers: { Authorization: `Bearer ${token}` }
      });
      
      setCurrentUser(userResponse.data);
      return userResponse.data;
    } catch (error) {
      if (error.response && error.response.data && error.response.data.detail) {
        throw error.response.data.detail;
      } else if (error.message) {
        throw error.message;
      } else {
        throw "Invalid username or password";
      }
    }
  };

  const logout = () => {
    localStorage.removeItem('token');
    setCurrentUser(null);
    navigate('/login');
  };

  return (
    <AuthContext.Provider value={{ 
      currentUser, 
      register, 
      login, 
      logout, 
      loading 
    }}>
      {children}
    </AuthContext.Provider>
  );
};