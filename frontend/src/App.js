import React, { useState } from 'react';
import { ThemeProvider, createTheme, CssBaseline, Container, Alert, Snackbar } from '@mui/material';
import { motion, AnimatePresence } from 'framer-motion';
import UserInputForm from './components/UserInputForm';
import RecommendationResult from './components/RecommendationResult';
import LoadingAnimation from './components/LoadingAnimation';
import { fashionApi } from './services/api';

// Custom theme
const theme = createTheme({
  palette: {
    primary: {
      main: '#667eea',
      light: '#764ba2',
    },
    secondary: {
      main: '#ff6b6b',
    },
    background: {
      default: 'transparent',
    },
  },
  typography: {
    fontFamily: 'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
    h4: {
      fontWeight: 600,
    },
    h5: {
      fontWeight: 500,
    },
  },
  components: {
    MuiCard: {
      styleOverrides: {
        root: {
          borderRadius: 16,
          boxShadow: '0 10px 30px rgba(0,0,0,0.1)',
          backdropFilter: 'blur(10px)',
          backgroundColor: 'rgba(255, 255, 255, 0.95)',
        },
      },
    },
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: 8,
          textTransform: 'none',
          fontWeight: 500,
        },
      },
    },
  },
});

function App() {
  const [currentView, setCurrentView] = useState('form'); // 'form', 'loading', 'result'
  const [recommendation, setRecommendation] = useState(null);
  const [loading, setLoading] = useState(false);
  const [loadingStage, setLoadingStage] = useState('processing');
  const [error, setError] = useState(null);
  const [snackbarOpen, setSnackbarOpen] = useState(false);

  const handleFormSubmit = async (formData) => {
    try {
      setLoading(true);
      setCurrentView('loading');
      setError(null);
      
      // Simulate different loading stages for better UX
      setLoadingStage('analyzing');
      await new Promise(resolve => setTimeout(resolve, 1000));
      
      setLoadingStage('generating_description');
      await new Promise(resolve => setTimeout(resolve, 1500));
      
      setLoadingStage('generating_image');
      await new Promise(resolve => setTimeout(resolve, 1500));
      
      setLoadingStage('finding_links');
      
      // Make the actual API call
      const result = await fashionApi.createRecommendation(formData);
      
      setRecommendation(result);
      setCurrentView('result');
      
    } catch (err) {
      console.error('Error creating recommendation:', err);
      setError(err.message || 'Failed to create recommendation. Please try again.');
      setCurrentView('form');
      setSnackbarOpen(true);
    } finally {
      setLoading(false);
    }
  };

  const handleNewRecommendation = () => {
    setCurrentView('form');
    setRecommendation(null);
    setError(null);
    setLoadingStage('processing');
  };

  const handleCloseSnackbar = () => {
    setSnackbarOpen(false);
  };

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <div style={{ 
        minHeight: '100vh',
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        paddingTop: '2rem',
        paddingBottom: '2rem'
      }}>
        <Container maxWidth="lg">
          <AnimatePresence mode="wait">
            {currentView === 'form' && (
              <motion.div
                key="form"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                transition={{ duration: 0.3 }}
              >
                <UserInputForm 
                  onSubmit={handleFormSubmit} 
                  loading={loading}
                />
              </motion.div>
            )}
            
            {currentView === 'loading' && (
              <motion.div
                key="loading"
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                exit={{ opacity: 0, scale: 0.9 }}
                transition={{ duration: 0.3 }}
              >
                <LoadingAnimation stage={loadingStage} />
              </motion.div>
            )}
            
            {currentView === 'result' && recommendation && (
              <motion.div
                key="result"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                transition={{ duration: 0.3 }}
              >
                <RecommendationResult 
                  result={recommendation}
                  onNewRecommendation={handleNewRecommendation}
                />
              </motion.div>
            )}
          </AnimatePresence>
        </Container>

        {/* Error Snackbar */}
        <Snackbar
          open={snackbarOpen}
          autoHideDuration={6000}
          onClose={handleCloseSnackbar}
          anchorOrigin={{ vertical: 'bottom', horizontal: 'center' }}
        >
          <Alert 
            onClose={handleCloseSnackbar} 
            severity="error" 
            sx={{ width: '100%' }}
          >
            {error}
          </Alert>
        </Snackbar>
      </div>
    </ThemeProvider>
  );
}

export default App;