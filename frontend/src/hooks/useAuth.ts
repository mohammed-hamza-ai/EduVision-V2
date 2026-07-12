import {
  useState,
} from "react";

import type {
  User,
} from "../types/auth";

const TOKEN_KEY = "eduvision_token";

export function useAuth() {
  const [token, setToken] = useState<
    string | null
  >(
    localStorage.getItem(
      TOKEN_KEY,
    ),
  );

  const [user, setUser] = useState<
    User | null
  >(
    null,
  );

  function login(
    accessToken: string,
    authenticatedUser: User,
  ) {
    localStorage.setItem(
      TOKEN_KEY,
      accessToken,
    );

    setToken(
      accessToken,
    );

    setUser(
      authenticatedUser,
    );
  }

  function logout() {
    localStorage.removeItem(
      TOKEN_KEY,
    );

    setToken(
      null,
    );

    setUser(
      null,
    );
  }

  return {
    token,
    user,
    isAuthenticated: token !== null,
    login,
    logout,
  };
}