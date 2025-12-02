import React from 'react';
import { ActivityIndicator, View } from 'react-native';
import * as SecureStore from 'expo-secure-store';
import { apiClient, bootstrapTokens, storeTokens, clearTokens } from '../api/apiClient';
import { LoginScreen } from '../screens/Login';
import { AuthNavigator } from './AuthNavigator';

interface AuthState {
  role?: 'admin' | 'faculty' | 'student';
  fullName?: string;
  loading: boolean;
}

interface AuthContextShape {
  state: AuthState;
  login: (username: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
}

const ROLE_KEY = 'studx_role';
const NAME_KEY = 'studx_name';

export const AuthContext = React.createContext<AuthContextShape | undefined>(undefined);

export const RootNavigator = () => {
  return (
    <AuthProvider>
      <AuthGate />
    </AuthProvider>
  );
};

const AuthGate = () => {
  const context = React.useContext(AuthContext);
  if (!context) return null;
  if (context.state.loading) {
    return (
      <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
        <ActivityIndicator size="large" />
      </View>
    );
  }
  if (context.state.role) {
    return <AuthNavigator role={context.state.role} fullName={context.state.fullName || ''} onLogout={context.logout} />;
  }
  return <LoginScreen onSubmit={context.login} loading={context.state.loading} />;
};

const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [state, setState] = React.useState<AuthState>({ loading: true });

  React.useEffect(() => {
    const load = async () => {
      await bootstrapTokens();
      const role = (await SecureStore.getItemAsync(ROLE_KEY)) as AuthState['role'];
      const fullName = await SecureStore.getItemAsync(NAME_KEY);
      setState({ role: role || undefined, fullName: fullName || undefined, loading: false });
    };
    load();
  }, []);

  const login = React.useCallback(async (username: string, password: string) => {
    const body = new URLSearchParams({ username, password }).toString();
    const response = await apiClient.post('/auth/login', body, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    });
    await storeTokens(response.data.access_token, response.data.refresh_token);
    await SecureStore.setItemAsync(ROLE_KEY, response.data.role);
    await SecureStore.setItemAsync(NAME_KEY, response.data.full_name);
    setState({ role: response.data.role, fullName: response.data.full_name, loading: false });
  }, []);

  const logout = React.useCallback(async () => {
    await clearTokens();
    await SecureStore.deleteItemAsync(ROLE_KEY);
    await SecureStore.deleteItemAsync(NAME_KEY);
    setState({ loading: false });
  }, []);

  return (
    <AuthContext.Provider value={{ state, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};
