import React from 'react';
import { Box, Typography, LinearProgress, Card, CardContent } from '@mui/material';
import { motion } from 'framer-motion';
import { Rings } from 'react-loader-spinner';

const LoadingAnimation = ({ stage = 'processing' }) => {
  const getStageMessage = () => {
    switch (stage) {
      case 'analyzing':
        return {
          title: 'Analyzing Your Style Profile 👤',
          subtitle: 'Understanding your preferences and requirements...',
          progress: 25
        };
      case 'generating_description':
        return {
          title: 'Crafting Your Outfit Description ✍️',
          subtitle: 'AI is creating personalized recommendations...',
          progress: 50
        };
      case 'generating_image':
        return {
          title: 'Visualizing Your Look 🎨',
          subtitle: 'Creating your outfit image...',
          progress: 75
        };
      case 'finding_links':
        return {
          title: 'Finding Shopping Links 🔗',
          subtitle: 'Searching for the best deals and options...',
          progress: 90
        };
      default:
        return {
          title: 'Creating Your Perfect Outfit ✨',
          subtitle: 'Our AI stylists are working their magic...',
          progress: 50
        };
    }
  };

  const stageInfo = getStageMessage();

  const tips = [
    '💡 Tip: Outfit recommendations consider your cultural background for appropriate styles',
    '👗 Did you know? Body shape recommendations can enhance your best features',
    '🎯 Fun fact: AI analyzes thousands of fashion combinations per second',
    '🌍 Global style: We incorporate fashion trends from around the world',
    '💰 Smart shopping: We find options within your budget range',
  ];

  const [currentTip, setCurrentTip] = React.useState(0);

  React.useEffect(() => {
    const interval = setInterval(() => {
      setCurrentTip((prev) => (prev + 1) % tips.length);
    }, 3000);
    return () => clearInterval(interval);
  }, [tips.length]);

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.5 }}
    >
      <Box sx={{ maxWidth: 600, mx: 'auto', p: 2 }}>
        <Card sx={{ 
          textAlign: 'center', 
          background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
          color: 'white',
          boxShadow: '0 20px 40px rgba(0,0,0,0.1)'
        }}>
          <CardContent sx={{ p: 4 }}>
            {/* Main loading animation */}
            <motion.div
              animate={{
                rotate: 360,
              }}
              transition={{
                duration: 2,
                repeat: Infinity,
                ease: "linear"
              }}
            >
              <Rings
                height="80"
                width="80"
                color="#ffffff"
                radius="6"
                wrapperStyle={{ justifyContent: 'center' }}
                visible={true}
              />
            </motion.div>

            {/* Stage title and subtitle */}
            <motion.div
              key={stage}
              initial={{ y: 20, opacity: 0 }}
              animate={{ y: 0, opacity: 1 }}
              transition={{ duration: 0.3 }}
            >
              <Typography variant="h5" gutterBottom sx={{ mt: 3, fontWeight: 600 }}>
                {stageInfo.title}
              </Typography>
              <Typography variant="body1" sx={{ mb: 3, opacity: 0.9 }}>
                {stageInfo.subtitle}
              </Typography>
            </motion.div>

            {/* Progress bar */}
            <Box sx={{ mb: 4 }}>
              <LinearProgress 
                variant="determinate" 
                value={stageInfo.progress}
                sx={{ 
                  height: 8, 
                  borderRadius: 4,
                  backgroundColor: 'rgba(255, 255, 255, 0.2)',
                  '& .MuiLinearProgress-bar': {
                    backgroundColor: '#ffffff',
                    borderRadius: 4,
                  }
                }}
              />
              <Typography variant="caption" sx={{ mt: 1, display: 'block', opacity: 0.8 }}>
                {stageInfo.progress}% Complete
              </Typography>
            </Box>

            {/* Rotating tips */}
            <motion.div
              key={currentTip}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -10 }}
              transition={{ duration: 0.5 }}
            >
              <Card sx={{ 
                backgroundColor: 'rgba(255, 255, 255, 0.1)', 
                backdropFilter: 'blur(10px)',
                border: '1px solid rgba(255, 255, 255, 0.2)'
              }}>
                <CardContent sx={{ py: 2 }}>
                  <Typography variant="body2" sx={{ fontStyle: 'italic' }}>
                    {tips[currentTip]}
                  </Typography>
                </CardContent>
              </Card>
            </motion.div>

            {/* Processing indicators */}
            <Box sx={{ mt: 4, display: 'flex', justifyContent: 'center', gap: 1 }}>
              {[1, 2, 3, 4].map((dot, index) => (
                <motion.div
                  key={dot}
                  animate={{
                    scale: [1, 1.2, 1],
                    opacity: [0.5, 1, 0.5],
                  }}
                  transition={{
                    duration: 1,
                    repeat: Infinity,
                    delay: index * 0.2,
                  }}
                >
                  <Box
                    sx={{
                      width: 8,
                      height: 8,
                      borderRadius: '50%',
                      backgroundColor: 'white',
                    }}
                  />
                </motion.div>
              ))}
            </Box>
          </CardContent>
        </Card>

        {/* Additional context */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1, duration: 0.5 }}
        >
          <Typography 
            variant="caption" 
            sx={{ 
              display: 'block', 
              textAlign: 'center', 
              mt: 2, 
              color: 'text.secondary' 
            }}
          >
            This usually takes 30-60 seconds. Please don't close this window.
          </Typography>
        </motion.div>
      </Box>
    </motion.div>
  );
};

export default LoadingAnimation;