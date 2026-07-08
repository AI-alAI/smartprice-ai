import api from '@/lib/axios'
import type { Product, ProductSearchParams, ProductSearchResponse, Store } from '@/types'

export const productService = {
  async searchProducts(params: ProductSearchParams): Promise<ProductSearchResponse> {
    const response = await api.get<ProductSearchResponse>('/products', { params })
    return response.data
  },

  async getProduct(id: number): Promise<Product> {
    const response = await api.get<Product>(`/products/${id}`)
    return response.data
  },

  async getStores(): Promise<Store[]> {
    const response = await api.get<Store[]>('/products/stores/all')
    return response.data
  }
}
