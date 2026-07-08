'use client'

import React, { useState } from 'react'
import { useParams } from 'next/navigation'
import { Heart, Share2, Bell, ChevronRight, Check, Sparkles } from 'lucide-react'
import { Navbar } from '@/components/layout/Navbar'
import { Footer } from '@/components/layout/Footer'
import { Button } from '@/components/ui/Button'
import { Card, CardContent, CardHeader } from '@/components/ui/Card'
import { RatingStars } from '@/components/shared/RatingStars'
import { DiscountBadge } from '@/components/shared/DiscountBadge'
import { PriceBadge } from '@/components/shared/PriceBadge'
import { StoreBadge } from '@/components/shared/StoreBadge'
import { ProductCard } from '@/components/shared/ProductCard'
import { trendingProducts, featuredDeals } from '@/lib/data'

export default function ProductDetailsPage() {
  const params = useParams()
  const productId = params.id as string
  
  const [isFavorite, setIsFavorite] = useState(false)
  const [showAlertModal, setShowAlertModal] = useState(false)
  const [alertPrice, setAlertPrice] = useState('')

  // Find product (in real app, this would be an API call)
  const allProducts = [...trendingProducts, ...featuredDeals]
  const product = allProducts.find(p => p.id === productId) || trendingProducts[0]

  const relatedProducts = allProducts.filter(p => p.id !== productId && p.category === product.category).slice(0, 4)

  const specifications = [
    { label: 'Brand', value: 'Apple' },
    { label: 'Model', value: 'iPhone 15 Pro Max' },
    { label: 'Color', value: 'Natural Titanium' },
    { label: 'Storage', value: '256GB' },
    { label: 'Display', value: '6.7-inch Super Retina XDR' },
    { label: 'Processor', value: 'A17 Pro chip' },
    { label: 'Camera', value: '48MP Main + 12MP Ultra Wide' },
    { label: 'Battery', value: '4422 mAh' },
  ]

  const handleBuyNow = () => {
    window.open('#', '_blank')
  }

  const handleComparePrices = () => {
    window.location.href = `/search?q=${encodeURIComponent(product.name)}`
  }

  const handleCreateAlert = () => {
    setShowAlertModal(true)
  }

  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      <main className="container mx-auto px-4 py-8">
        {/* Breadcrumb */}
        <nav className="flex items-center gap-2 text-sm text-gray-600 mb-8">
          <a href="/" className="hover:text-primary">Home</a>
          <ChevronRight className="w-4 h-4" />
          <a href="/category/electronics" className="hover:text-primary">Electronics</a>
          <ChevronRight className="w-4 h-4" />
          <span className="text-gray-900">{product.name}</span>
        </nav>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 mb-16">
          {/* Product Image */}
          <div className="space-y-4">
            <div className="aspect-square bg-gray-100 rounded-2xl overflow-hidden">
              <img
                src={product.image}
                alt={product.name}
                className="w-full h-full object-cover"
              />
            </div>
            <div className="grid grid-cols-4 gap-4">
              {[...Array(4)].map((_, i) => (
                <div key={i} className="aspect-square bg-gray-100 rounded-lg overflow-hidden cursor-pointer hover:ring-2 hover:ring-primary transition-all">
                  <img
                    src={product.image}
                    alt={`${product.name} view ${i + 1}`}
                    className="w-full h-full object-cover"
                  />
                </div>
              ))}
            </div>
          </div>

          {/* Product Info */}
          <div className="space-y-6">
            <div>
              <div className="flex items-start justify-between mb-4">
                <h1 className="text-2xl md:text-3xl font-bold text-gray-900">{product.name}</h1>
                <button
                  onClick={() => setIsFavorite(!isFavorite)}
                  className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                >
                  <Heart
                    className={`w-6 h-6 ${isFavorite ? 'fill-red-500 text-red-500' : 'text-gray-400'}`}
                  />
                </button>
              </div>

              <div className="flex items-center gap-4 mb-4">
                <RatingStars rating={product.rating} />
                <span className="text-gray-600">{product.rating} ({product.reviewCount?.toLocaleString()} reviews)</span>
              </div>

              <div className="flex items-center gap-3 mb-4">
                <StoreBadge storeName={product.store.name} storeLogo={product.store.logo} />
                {product.discount && <DiscountBadge discount={product.discount} />}
              </div>
            </div>

            {/* Price */}
            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between mb-4">
                  <PriceBadge
                    price={product.price}
                    originalPrice={product.originalPrice}
                    size="lg"
                  />
                  {product.discount && (
                    <span className="text-green-600 font-semibold">Save ${((product.originalPrice || 0) - product.price).toFixed(2)}</span>
                  )}
                </div>
                <div className="flex gap-3">
                  <Button size="lg" className="flex-1" onClick={handleBuyNow}>
                    Buy Now
                  </Button>
                  <Button size="lg" variant="outline" className="flex-1" onClick={handleComparePrices}>
                    Compare Prices
                  </Button>
                </div>
              </CardContent>
            </Card>

            {/* Quick Actions */}
            <div className="flex gap-3">
              <Button variant="outline" className="flex-1" onClick={() => setIsFavorite(!isFavorite)}>
                <Heart className={`w-4 h-4 mr-2 ${isFavorite ? 'fill-red-500 text-red-500' : ''}`} />
                {isFavorite ? 'Saved' : 'Add to Favorites'}
              </Button>
              <Button variant="outline" className="flex-1" onClick={handleCreateAlert}>
                <Bell className="w-4 h-4 mr-2" />
                Create Price Alert
              </Button>
              <Button variant="outline" size="icon">
                <Share2 className="w-4 h-4" />
              </Button>
            </div>

            {/* Specifications */}
            <Card>
              <CardHeader>
                <h2 className="text-xl font-semibold text-gray-900">Specifications</h2>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {specifications.map((spec, index) => (
                    <div key={index} className="flex justify-between py-2 border-b border-gray-100 last:border-0">
                      <span className="text-gray-600">{spec.label}</span>
                      <span className="font-medium text-gray-900">{spec.value}</span>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </div>
        </div>

        {/* Price History Placeholder */}
        <Card className="mb-16">
          <CardHeader>
            <h2 className="text-xl font-semibold text-gray-900">Price History</h2>
          </CardHeader>
          <CardContent>
            <div className="h-64 bg-gray-50 rounded-lg flex items-center justify-center">
              <div className="text-center text-gray-500">
                <Sparkles className="w-12 h-12 mx-auto mb-4 text-gray-300" />
                <p>Price history chart coming soon</p>
                <p className="text-sm mt-2">Track price changes over time</p>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* AI Recommendation Placeholder */}
        <Card className="mb-16 bg-gradient-to-br from-blue-50 to-white">
          <CardHeader>
            <div className="flex items-center gap-2">
              <Sparkles className="w-5 h-5 text-primary" />
              <h2 className="text-xl font-semibold text-gray-900">AI Recommendation</h2>
            </div>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div className="flex items-start gap-3">
                <div className="w-8 h-8 bg-green-100 rounded-full flex items-center justify-center flex-shrink-0 mt-1">
                  <Check className="w-4 h-4 text-green-600" />
                </div>
                <div>
                  <p className="font-medium text-gray-900">Good Deal</p>
                  <p className="text-gray-600 text-sm">This price is lower than the average market price by {product.discount || 8}%</p>
                </div>
              </div>
              <div className="flex items-start gap-3">
                <div className="w-8 h-8 bg-blue-100 rounded-full flex items-center justify-center flex-shrink-0 mt-1">
                  <Sparkles className="w-4 h-4 text-blue-600" />
                </div>
                <div>
                  <p className="font-medium text-gray-900">AI Insight</p>
                  <p className="text-gray-600 text-sm">Based on historical data, prices for this product typically drop during holiday sales. Consider setting a price alert.</p>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Related Products */}
        <section>
          <h2 className="text-2xl font-bold text-gray-900 mb-6">Related Products</h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {relatedProducts.length > 0 ? (
              relatedProducts.map((relatedProduct) => (
                <ProductCard key={relatedProduct.id} product={relatedProduct} />
              ))
            ) : (
              trendingProducts.slice(0, 4).map((relatedProduct) => (
                <ProductCard key={relatedProduct.id} product={relatedProduct} />
              ))
            )}
          </div>
        </section>
      </main>

      {/* Price Alert Modal */}
      {showAlertModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm">
          <Card className="w-full max-w-md">
            <CardHeader>
              <h2 className="text-xl font-semibold text-gray-900">Create Price Alert</h2>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Alert me when price drops below
                </label>
                <div className="relative">
                  <span className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500">$</span>
                  <input
                    type="number"
                    value={alertPrice}
                    onChange={(e) => setAlertPrice(e.target.value)}
                    placeholder={product.price.toFixed(2)}
                    className="w-full pl-8 pr-4 py-2 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                  />
                </div>
              </div>
              <div className="flex gap-3">
                <Button variant="outline" className="flex-1" onClick={() => setShowAlertModal(false)}>
                  Cancel
                </Button>
                <Button className="flex-1" onClick={() => setShowAlertModal(false)}>
                  Create Alert
                </Button>
              </div>
            </CardContent>
          </Card>
        </div>
      )}

      <Footer />
    </div>
  )
}
