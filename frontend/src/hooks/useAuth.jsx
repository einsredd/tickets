import React, { createContext, useContext, useEffect, useState } from "react";
import { api, setAuthToken } from "../api/client";

const AuthContext = createContext();

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const stored = localStorage.getItem("auth");
    if (stored) {
      const parsed = JSON.parse(stored);
      setAuthToken(parsed.access);
      setUser(parsed.user);
    }
    setLoading(false);
  }, []);

  const login = async (username, password) => {
    const tokenRes = await api.post("/auth/token/", { username, password });
    const { access, refresh } = tokenRes.data;
    setAuthToken(access);
    const meRes = await api.get("/me/");
    const payload = { user: meRes.data, access, refresh };
    localStorage.setItem("auth", JSON.stringify(payload));
    setUser(meRes.data);
    return meRes.data;
  };

  const logout = () => {
    localStorage.removeItem("auth");
    setAuthToken(null);
    setUser(null);
  };

  return <AuthContext.Provider value={{ user, login, logout, loading }}>{children}</AuthContext.Provider>;
};

export const useAuth = () => useContext(AuthContext);
