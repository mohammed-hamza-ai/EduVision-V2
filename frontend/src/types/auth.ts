export interface User {
  user_id: string;
  name: string;
  email: string;
}

export interface GoogleLoginRequest {
  id_token: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  user: User;
}