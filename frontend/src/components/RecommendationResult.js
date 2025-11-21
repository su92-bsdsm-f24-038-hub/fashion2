import React from 'react';
import {
  Box,
  Card,
  CardContent,
  CardMedia,
  Typography,
  Button,
  Chip,
  Grid,
  IconButton,
  Link,
  Divider,
  Alert
} from '@mui/material';
import {
  ShoppingBag,
  AccessTime,
  Refresh,
  Share,
  Favorite,
  FavoriteBorder
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useState } from 'react';

const RecommendationResult = ({ result, onNewRecommendation }) => {
  const [liked, setLiked] = useState(false);
  const [copiedLink, setCopiedLink] = useState('');

  const handleLinkClick = (link, index) => {
    // Track link clicks and provide feedback
    setCopiedLink(`link-${index}`);
    setTimeout(() => setCopiedLink(''), 2000);
    window.open(link, '_blank', 'noopener,noreferrer');
  };

  const handleShare = async () => {
    if (navigator.share) {
      try {
        await navigator.share({
          title: 'My Fashion Recommendation',
          text: result.outfit_description,
          url: window.location.href,
        });
      } catch (err) {
        console.log('Error sharing:', err);
      }
    } else {
      // Fallback: copy to clipboard
      navigator.clipboard.writeText(`Check out my fashion recommendation: ${result.outfit_description}`);
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 50 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6 }}
    >
      <Box sx={{ maxWidth: 1000, mx: 'auto', p: 2 }}>
        {/* Header */}
        <Box sx={{ textAlign: 'center', mb: 3 }}>
          <Typography variant="h4" component="h1" gutterBottom color="primary">
            Your Perfect Outfit, {result.user_name}! ✨
          </Typography>
          {result.processing_time && (
            <Chip 
              icon={<AccessTime />} 
              label={`Generated in ${result.processing_time.toFixed(1)}s`}
              variant="outlined"
              size="small"
            />
          )}
        </Box>

        <Grid container spacing={4}>
          {/* Outfit Image */}
          <Grid item xs={12} md={6}>
            <motion.div
              initial={{ scale: 0.9, opacity: 0 }}
              animate={{ scale: 1, opacity: 1 }}
              transition={{ duration: 0.5, delay: 0.2 }}
            >
              <Card sx={{ position: 'relative', overflow: 'hidden' }}>
                {result.outfit_image_url && result.outfit_image_url !== '' ? (
                  <CardMedia
                    component="img"
                    height="500"
                    image={result.outfit_image_url.startsWith('/') ? `http://localhost:8000${result.outfit_image_url}` : result.outfit_image_url}
                    alt="Your recommended outfit"
                    sx={{ objectFit: 'cover' }}
                    onError={(e) => {
                      console.error('Image load error:', result.outfit_image_url);
                      e.target.style.display = 'none';
                      e.target.parentElement.innerHTML = `<div style="height:500px;display:flex;align-items:center;justify-content:center;flex-direction:column;background:#f5f5f5;"><div style="font-size:60px;color:#999;margin-bottom:16px;">🎨</div><div style="color:#666;">Image generation in progress...</div></div>`;
                    }}
                  />
                ) : (
                  <Box
                    sx={{
                      height: 500,
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      bgcolor: 'grey.100',
                      flexDirection: 'column'
                    }}
                  >
                    <ShoppingBag sx={{ fontSize: 60, color: 'grey.400', mb: 2 }} />
                    <Typography variant="body1" color="text.secondary">
                      Generating your personalized outfit image...
                    </Typography>
                    <Typography variant="caption" color="text.secondary" sx={{ mt: 1 }}>
                      This may take 30-60 seconds
                    </Typography>
                  </Box>
                )}
                
                {/* Action buttons overlay */}
                <Box
                  sx={{
                    position: 'absolute',
                    top: 16,
                    right: 16,
                    display: 'flex',
                    gap: 1
                  }}
                >
                  <IconButton
                    onClick={() => setLiked(!liked)}
                    sx={{ 
                      bgcolor: 'rgba(255, 255, 255, 0.9)',
                      '&:hover': { bgcolor: 'rgba(255, 255, 255, 1)' }
                    }}
                  >
                    {liked ? <Favorite color="error" /> : <FavoriteBorder />}
                  </IconButton>
                  <IconButton
                    onClick={handleShare}
                    sx={{ 
                      bgcolor: 'rgba(255, 255, 255, 0.9)',
                      '&:hover': { bgcolor: 'rgba(255, 255, 255, 1)' }
                    }}
                  >
                    <Share />
                  </IconButton>
                </Box>
              </Card>
            </motion.div>
          </Grid>

          {/* Outfit Description */}
          <Grid item xs={12} md={6}>
            <motion.div
              initial={{ x: 50, opacity: 0 }}
              animate={{ x: 0, opacity: 1 }}
              transition={{ duration: 0.5, delay: 0.4 }}
            >
              <Card sx={{ height: '100%' }}>
                <CardContent sx={{ p: 3, height: '100%', display: 'flex', flexDirection: 'column' }}>
                  <Typography variant="h5" gutterBottom color="primary">
                    Your Style Story
                  </Typography>
                  
                  <Typography 
                    variant="body1" 
                    sx={{ 
                      flex: 1, 
                      lineHeight: 1.7, 
                      fontSize: '1.1rem',
                      color: 'text.primary'
                    }}
                  >
                    {result.outfit_description}
                  </Typography>

                  <Divider sx={{ my: 2 }} />

                  <Box sx={{ textAlign: 'center' }}>
                    <Button
                      variant="outlined"
                      onClick={onNewRecommendation}
                      startIcon={<Refresh />}
                      sx={{ mr: 2 }}
                    >
                      Try Another Style
                    </Button>
                  </Box>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        </Grid>

        {/* Shopping Links */}
        {result.shopping_links && result.shopping_links.length > 0 && (
          <motion.div
            initial={{ y: 50, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ duration: 0.5, delay: 0.6 }}
          >
            <Card sx={{ mt: 4 }}>
              <CardContent sx={{ p: 3 }}>
                <Typography variant="h5" gutterBottom color="primary" sx={{ mb: 3 }}>
                  Shop the Look 🛍️
                </Typography>
                <Grid container spacing={2}>
                  {result.shopping_links.map((link, index) => (
                    <Grid item xs={12} sm={6} md={4} key={index}>
                      <motion.div
                        whileHover={{ scale: 1.02 }}
                        whileTap={{ scale: 0.98 }}
                      >
                        <Button
                          fullWidth
                          variant="contained"
                          onClick={() => handleLinkClick(link, index)}
                          sx={{
                            py: 1.5,
                            background: copiedLink === `link-${index}` 
                              ? 'linear-gradient(45deg, #4CAF50 30%, #8BC34A 90%)'
                              : 'linear-gradient(45deg, #2196F3 30%, #21CBF3 90%)',
                            '&:hover': {
                              background: 'linear-gradient(45deg, #1976D2 30%, #1CB5E0 90%)',
                            },
                            textTransform: 'none',
                            fontSize: '0.9rem',
                          }}
                        >
                          {copiedLink === `link-${index}` ? 'Opening...' : `Shop Item ${index + 1}`}
                        </Button>
                      </motion.div>
                    </Grid>
                  ))}
                </Grid>
                <Alert severity="info" sx={{ mt: 3 }}>
                  <Typography variant="body2">
                    💡 <strong>Pro Tip:</strong> These links are curated specifically for your style, budget, and occasion. 
                    Each item complements the others for a cohesive look!
                  </Typography>
                </Alert>
              </CardContent>
            </Card>
          </motion.div>
        )}

        {/* Call-to-action footer */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.5, delay: 0.8 }}
        >
          <Box sx={{ textAlign: 'center', mt: 4, p: 3, bgcolor: 'grey.50', borderRadius: 2 }}>
            <Typography variant="h6" gutterBottom>
              Love your new style? 💕
            </Typography>
            <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
              Share your outfit with friends or generate another recommendation
            </Typography>
            <Box sx={{ display: 'flex', gap: 2, justifyContent: 'center', flexWrap: 'wrap' }}>
              <Button 
                variant="contained" 
                onClick={handleShare}
                sx={{ minWidth: 120 }}
              >
                Share Style
              </Button>
              <Button 
                variant="outlined" 
                onClick={onNewRecommendation}
                sx={{ minWidth: 120 }}
              >
                New Recommendation
              </Button>
            </Box>
          </Box>
        </motion.div>
      </Box>
    </motion.div>
  );
};

export default RecommendationResult;