export interface User {
  id: number
  email: string
  full_name: string
  is_active: boolean
  is_admin: boolean
  created_at: string
  updated_at: string
}

export interface Product {
  id: number
  title: string
  brand: string
  category: string
  image: string
  description: string
  current_price: number
  currency: string
  rating: number
  store: string
  product_url: string
  created_at: string
  updated_at: string
}

export interface Store {
  id: number
  name: string
  url: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface Favorite {
  id: number
  user_id: number
  product_id: number
  product: Product
  created_at: string
}

export interface Alert {
  id: number
  user_id: number
  product_id: number
  product: Product
  target_price: number
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface LoginRequest {
  email: string
  password: string
}

export interface RegisterRequest {
  email: string
  password: string
  full_name: string
}

export interface AuthResponse {
  access_token: string
  token_type: string
  user: User
}

export interface ProductSearchParams {
  query?: string
  brand?: string
  category?: string
  sort_by?: 'price_asc' | 'price_desc' | 'rating_desc'
  page?: number
  limit?: number
}
