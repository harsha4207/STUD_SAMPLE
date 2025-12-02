import axios from 'axios';
import * as SecureStore from 'expo-secure-store';
import Constants from 'expo-constants';

const API_URL = Constants.expoConfig?.extra?.apiUrl || process.env.EXPO_PUBLIC_API_URL || 'http://localhost:8000';
const ACCESS_KEY = 'studx_access';
const REFRESH_KEY = 'studx_refresh';

let accessToken: string | null = null;
let refreshToken: string | null = null;

export const apiClient = axios.create({
  baseURL: API_URL,
});

apiClient.interceptors.request.use((config) => {
  if (accessToken) {
    config.headers = {
      ...config.headers,
      Authorization: `Bearer ${accessToken}`,
    };
  }
  return config;
});

apiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401 && refreshToken) {
      try {
        const refreshed = await apiClient.post('/auth/refresh', { refresh_token: refreshToken });
        await storeTokens(refreshed.data.access_token, refreshToken);
        error.config.headers.Authorization = `Bearer ${accessToken}`;
        return apiClient.request(error.config);
      } catch (refreshError) {
        await clearTokens();
      }
    }
    return Promise.reject(error);
  }
);

export async function bootstrapTokens() {
  accessToken = (await SecureStore.getItemAsync(ACCESS_KEY)) || null;
  refreshToken = (await SecureStore.getItemAsync(REFRESH_KEY)) || null;
  return { accessToken, refreshToken };
}

export async function storeTokens(access: string, refresh: string) {
  accessToken = access;
  refreshToken = refresh;
  await SecureStore.setItemAsync(ACCESS_KEY, access);
  await SecureStore.setItemAsync(REFRESH_KEY, refresh);
}

export async function clearTokens() {
  accessToken = null;
  refreshToken = null;
  await SecureStore.deleteItemAsync(ACCESS_KEY);
  await SecureStore.deleteItemAsync(REFRESH_KEY);
}

export function getBaseUrl() {
  return API_URL;
}
