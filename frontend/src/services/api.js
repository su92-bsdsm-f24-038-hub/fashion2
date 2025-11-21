import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 120000, // 2 minutes timeout
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
apiClient.interceptors.request.use(
  (config) => {
    console.log('Making API request:', config.method?.toUpperCase(), config.url);
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
apiClient.interceptors.response.use(
  (response) => {
    console.log('API response received:', response.status, response.config.url);
    return response;
  },
  (error) => {
    console.error('API error:', error.response?.status, error.response?.data || error.message);
    return Promise.reject(error);
  }
);

export const fashionApi = {
  // Upload user image
  uploadImage: async (file) => {
    try {
      const formData = new FormData();
      formData.append('file', file);
      
      const response = await apiClient.post('/upload-image', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      return response.data.image_url;
    } catch (error) {
      throw new Error(`Failed to upload image: ${error.response?.data?.detail || error.message}`);
    }
  },

  // Get style options for form
  getStyleOptions: async () => {
    try {
      const response = await apiClient.get('/styles');
      return response.data;
    } catch (error) {
      throw new Error(`Failed to fetch style options: ${error.response?.data?.detail || error.message}`);
    }
  },

  // Create recommendation (synchronous)
  createRecommendation: async (userInput) => {
    try {
      const response = await apiClient.post('/recommend', userInput);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to create recommendation: ${error.response?.data?.detail || error.message}`);
    }
  },

  // Create recommendation (asynchronous)
  createAsyncRecommendation: async (userInput) => {
    try {
      const response = await apiClient.post('/recommend/async', userInput);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to create async recommendation: ${error.response?.data?.detail || error.message}`);
    }
  },

  // Get task status
  getTaskStatus: async (taskId) => {
    try {
      const response = await apiClient.get(`/task/${taskId}`);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to get task status: ${error.response?.data?.detail || error.message}`);
    }
  },

  // Get task result
  getTaskResult: async (taskId) => {
    try {
      const response = await apiClient.get(`/task/${taskId}/result`);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to get task result: ${error.response?.data?.detail || error.message}`);
    }
  },

  // Delete task
  deleteTask: async (taskId) => {
    try {
      const response = await apiClient.delete(`/task/${taskId}`);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to delete task: ${error.response?.data?.detail || error.message}`);
    }
  },
};

export default apiClient;