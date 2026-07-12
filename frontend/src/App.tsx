import {
  LoginPage,
} from "./pages/LoginPage";

import {
  ChatPage,
} from "./pages/ChatPage";

import {
  useAuth,
} from "./hooks/useAuth";

function App() {
  const auth = useAuth();

  if (!auth.isAuthenticated) {
    return (
      <LoginPage
        onLogin={auth.login}
      />
    );
  }

  return (
    <ChatPage />
  );
}

export default App;