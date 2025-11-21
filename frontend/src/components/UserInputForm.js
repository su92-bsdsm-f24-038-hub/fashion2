import React, { useState, useEffect } from 'react';
import {
  Box,
  TextField,
  Button,
  Typography,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Chip,
  FormControlLabel,
  Checkbox,
  Slider,
  Card,
  CardContent,
  Grid,
  Alert,
  CircularProgress,
  IconButton,
  Avatar
} from '@mui/material';
import { PhotoCamera, Close } from '@mui/icons-material';
import { useForm, Controller } from 'react-hook-form';
import { fashionApi } from '../services/api';

const UserInputForm = ({ onSubmit, loading }) => {
  const [styleOptions, setStyleOptions] = useState({});
  const [loadingOptions, setLoadingOptions] = useState(true);
  const [error, setError] = useState(null);
  const [uploadedImage, setUploadedImage] = useState(null);
  const [uploadingImage, setUploadingImage] = useState(false);
  const [imagePreview, setImagePreview] = useState(null);

  const { control, handleSubmit, watch, formState: { errors }, setValue } = useForm({
    defaultValues: {
      name: '',
      age: 25,
      culture: '',
      skin_tone: '',
      style_preferences: [],
      body_shape: '',
      budget: 500,
      occasion: '',
      location: '',
      function: '',
      gender: '',
      user_image_url: null
    }
  });

  const watchedBudget = watch('budget');

  const handleImageUpload = async (event) => {
    const file = event.target.files[0];
    if (!file) return;

    // Validate file type
    if (!file.type.startsWith('image/')) {
      setError('Please upload an image file');
      return;
    }

    // Validate file size (max 5MB)
    if (file.size > 5 * 1024 * 1024) {
      setError('Image size must be less than 5MB');
      return;
    }

    try {
      setUploadingImage(true);
      setError(null);

      // Create preview
      const reader = new FileReader();
      reader.onloadend = () => {
        setImagePreview(reader.result);
      };
      reader.readAsDataURL(file);

      // Upload to backend
      const imageUrl = await fashionApi.uploadImage(file);
      setUploadedImage(imageUrl);
      setValue('user_image_url', imageUrl);
      
    } catch (err) {
      console.error('Image upload error:', err);
      setError('Failed to upload image. Please try again.');
      setImagePreview(null);
      setUploadedImage(null);
    } finally {
      setUploadingImage(false);
    }
  };

  const handleRemoveImage = () => {
    setUploadedImage(null);
    setImagePreview(null);
    setValue('user_image_url', null);
  };

  useEffect(() => {
    loadStyleOptions();
  }, []);

  const loadStyleOptions = async () => {
    try {
      setLoadingOptions(true);
      const options = await fashionApi.getStyleOptions();
      setStyleOptions(options);
    } catch (err) {
      setError('Failed to load style options. Using defaults.');
      // Fallback options
      setStyleOptions({
        style_preferences: ['casual', 'formal', 'business', 'bohemian', 'minimalist', 'vintage', 'trendy', 'sporty'],
        body_shapes: ['pear', 'apple', 'hourglass', 'rectangle', 'inverted_triangle'],
        skin_tones: ['fair', 'light', 'medium', 'olive', 'dark', 'deep'],
        genders: ['male', 'female', 'non_binary', 'prefer_not_to_say']
      });
    } finally {
      setLoadingOptions(false);
    }
  };

  const formatLabel = (value) => {
    return value.split('_').map(word => 
      word.charAt(0).toUpperCase() + word.slice(1)
    ).join(' ');
  };

  if (loadingOptions) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="200px">
        <CircularProgress />
        <Typography variant="body1" sx={{ ml: 2 }}>
          Loading form options...
        </Typography>
      </Box>
    );
  }

  return (
    <Card sx={{ maxWidth: 800, mx: 'auto', p: 2 }}>
      <CardContent>
        <Typography variant="h5" component="h2" gutterBottom align="center" color="primary">
          Tell Us About Yourself
        </Typography>
        <Typography variant="body2" color="text.secondary" align="center" sx={{ mb: 2 }}>
          Help us create the perfect outfit recommendation just for you
        </Typography>
        
        {/* Info Banner */}
        <Alert severity="info" sx={{ mb: 3, borderRadius: 2 }}>
          <Typography variant="body2">
            🤖 <strong>AI-Powered Fashion:</strong> Upload your photo for realistic outfit visualization! 
            The system uses Stable Diffusion to generate images of YOU in the recommended outfits.
          </Typography>
        </Alert>

        {error && <Alert severity="warning" sx={{ mb: 2 }}>{error}</Alert>}

        <form onSubmit={handleSubmit(onSubmit)}>
          <Grid container spacing={3}>
            {/* Image Upload Section */}
            <Grid item xs={12}>
              <Card sx={{ p: 3, bgcolor: 'rgba(102, 126, 234, 0.08)', border: '2px dashed rgba(102, 126, 234, 0.4)' }}>
                <Box sx={{ display: 'flex', alignItems: 'center', mb: 1 }}>
                  <Typography variant="h6" gutterBottom fontWeight="600" sx={{ mb: 0 }}>
                    📸 Upload Your Photo
                  </Typography>
                  <Chip label="Recommended" color="primary" size="small" sx={{ ml: 2 }} />
                </Box>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                  Upload your photo to generate a <strong>realistic outfit image of YOU</strong> wearing the recommended clothes. The AI will transform your appearance to match the suggested outfit while keeping your face and body!
                </Typography>
                
                {imagePreview ? (
                  <Box>
                    <Box sx={{ position: 'relative', display: 'inline-block' }}>
                      <Avatar
                        src={imagePreview}
                        sx={{ width: 180, height: 180, border: '4px solid #667eea', boxShadow: 3 }}
                        variant="rounded"
                      />
                      <IconButton
                        onClick={handleRemoveImage}
                        disabled={loading}
                        sx={{
                          position: 'absolute',
                          top: -10,
                          right: -10,
                          bgcolor: 'error.main',
                          color: 'white',
                          '&:hover': { bgcolor: 'error.dark' },
                          width: 32,
                          height: 32
                        }}
                      >
                        <Close fontSize="small" />
                      </IconButton>
                    </Box>
                    <Alert severity="success" sx={{ mt: 2, maxWidth: 400 }}>
                      <Typography variant="body2">
                        ✨ <strong>Photo uploaded!</strong> Your outfit image will be generated based on this photo.
                      </Typography>
                    </Alert>
                  </Box>
                ) : (
                  <Button
                    variant="outlined"
                    component="label"
                    startIcon={uploadingImage ? <CircularProgress size={20} /> : <PhotoCamera />}
                    disabled={loading || uploadingImage}
                  >
                    {uploadingImage ? 'Uploading...' : 'Upload Photo'}
                    <input
                      type="file"
                      hidden
                      accept="image/*"
                      onChange={handleImageUpload}
                    />
                  </Button>
                )}
              </Card>
            </Grid>

            {/* Basic Information */}
            <Grid item xs={12} sm={6}>
              <Controller
                name="name"
                control={control}
                rules={{ required: 'Name is required', minLength: { value: 1, message: 'Name is required' } }}
                render={({ field }) => (
                  <TextField
                    {...field}
                    fullWidth
                    label="Name"
                    error={!!errors.name}
                    helperText={errors.name?.message}
                    disabled={loading}
                  />
                )}
              />
            </Grid>

            <Grid item xs={12} sm={6}>
              <Controller
                name="age"
                control={control}
                rules={{ required: 'Age is required', min: { value: 13, message: 'Age must be at least 13' } }}
                render={({ field }) => (
                  <TextField
                    {...field}
                    fullWidth
                    type="number"
                    label="Age"
                    error={!!errors.age}
                    helperText={errors.age?.message}
                    disabled={loading}
                    inputProps={{ min: 13, max: 120 }}
                  />
                )}
              />
            </Grid>

            <Grid item xs={12} sm={6}>
              <Controller
                name="culture"
                control={control}
                rules={{ required: 'Culture/Background is required' }}
                render={({ field }) => (
                  <TextField
                    {...field}
                    fullWidth
                    label="Culture/Background"
                    placeholder="e.g., American, Indian, Brazilian"
                    error={!!errors.culture}
                    helperText={errors.culture?.message}
                    disabled={loading}
                  />
                )}
              />
            </Grid>

            <Grid item xs={12} sm={6}>
              <Controller
                name="gender"
                control={control}
                rules={{ required: 'Gender is required' }}
                render={({ field }) => (
                  <FormControl fullWidth error={!!errors.gender} disabled={loading}>
                    <InputLabel>Gender</InputLabel>
                    <Select {...field} label="Gender">
                      {styleOptions.genders?.map((gender) => (
                        <MenuItem key={gender} value={gender}>
                          {formatLabel(gender)}
                        </MenuItem>
                      ))}
                    </Select>
                    {errors.gender && (
                      <Typography variant="caption" color="error" sx={{ ml: 2, mt: 0.5 }}>
                        {errors.gender.message}
                      </Typography>
                    )}
                  </FormControl>
                )}
              />
            </Grid>

            {/* Physical Attributes */}
            <Grid item xs={12} sm={6}>
              <Controller
                name="skin_tone"
                control={control}
                rules={{ required: 'Skin tone is required' }}
                render={({ field }) => (
                  <FormControl fullWidth error={!!errors.skin_tone} disabled={loading}>
                    <InputLabel>Skin Tone</InputLabel>
                    <Select {...field} label="Skin Tone">
                      {styleOptions.skin_tones?.map((tone) => (
                        <MenuItem key={tone} value={tone}>
                          {formatLabel(tone)}
                        </MenuItem>
                      ))}
                    </Select>
                    {errors.skin_tone && (
                      <Typography variant="caption" color="error" sx={{ ml: 2, mt: 0.5 }}>
                        {errors.skin_tone.message}
                      </Typography>
                    )}
                  </FormControl>
                )}
              />
            </Grid>

            <Grid item xs={12} sm={6}>
              <Controller
                name="body_shape"
                control={control}
                rules={{ required: 'Body shape is required' }}
                render={({ field }) => (
                  <FormControl fullWidth error={!!errors.body_shape} disabled={loading}>
                    <InputLabel>Body Shape</InputLabel>
                    <Select {...field} label="Body Shape">
                      {styleOptions.body_shapes?.map((shape) => (
                        <MenuItem key={shape} value={shape}>
                          {formatLabel(shape)}
                        </MenuItem>
                      ))}
                    </Select>
                    {errors.body_shape && (
                      <Typography variant="caption" color="error" sx={{ ml: 2, mt: 0.5 }}>
                        {errors.body_shape.message}
                      </Typography>
                    )}
                  </FormControl>
                )}
              />
            </Grid>

            {/* Style Preferences */}
            <Grid item xs={12}>
              <Controller
                name="style_preferences"
                control={control}
                rules={{ 
                  required: 'At least one style preference is required',
                  validate: (value) => {
                    if (!Array.isArray(value) || value.length === 0) {
                      return 'At least one style preference is required';
                    }
                    if (value.length > 3) {
                      return 'Please select no more than 3 style preferences';
                    }
                    return true;
                  }
                }}
                render={({ field }) => (
                  <FormControl fullWidth error={!!errors.style_preferences} disabled={loading}>
                    <InputLabel>Style Preferences (Select up to 3)</InputLabel>
                    <Select
                      {...field}
                      value={Array.isArray(field.value) ? field.value : []}
                      onChange={(event) => field.onChange(event.target.value)}
                      multiple
                      label="Style Preferences (Select up to 3)"
                      renderValue={(selected) => (
                        <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>
                          {Array.isArray(selected) ? selected.map((value) => (
                            <Chip key={value} label={formatLabel(value)} size="small" />
                          )) : null}
                        </Box>
                      )}
                    >
                      {styleOptions.style_preferences?.map((style) => (
                        <MenuItem key={style} value={style}>
                          <Checkbox checked={Array.isArray(field.value) && field.value.indexOf(style) > -1} />
                          {formatLabel(style)}
                        </MenuItem>
                      ))}
                    </Select>
                    {errors.style_preferences && (
                      <Typography variant="caption" color="error" sx={{ ml: 2, mt: 0.5 }}>
                        {errors.style_preferences.message}
                      </Typography>
                    )}
                  </FormControl>
                )}
              />
            </Grid>

            {/* Budget */}
            <Grid item xs={12}>
              <Controller
                name="budget"
                control={control}
                rules={{ required: 'Budget is required', min: { value: 1, message: 'Budget must be at least $1' } }}
                render={({ field }) => (
                  <Box>
                    <Typography gutterBottom>
                      Budget: ${watchedBudget}
                    </Typography>
                    <Slider
                      {...field}
                      min={50}
                      max={5000}
                      step={50}
                      marks={[
                        { value: 50, label: '$50' },
                        { value: 500, label: '$500' },
                        { value: 1000, label: '$1000' },
                        { value: 2500, label: '$2500' },
                        { value: 5000, label: '$5000' }
                      ]}
                      valueLabelDisplay="auto"
                      valueLabelFormat={(value) => `$${value}`}
                      disabled={loading}
                    />
                    {errors.budget && (
                      <Typography variant="caption" color="error">
                        {errors.budget.message}
                      </Typography>
                    )}
                  </Box>
                )}
              />
            </Grid>

            {/* Context Information */}
            <Grid item xs={12} sm={6}>
              <Controller
                name="occasion"
                control={control}
                rules={{ required: 'Occasion is required' }}
                render={({ field }) => (
                  <TextField
                    {...field}
                    fullWidth
                    label="Occasion"
                    placeholder="e.g., Wedding, Work meeting, Date night"
                    error={!!errors.occasion}
                    helperText={errors.occasion?.message}
                    disabled={loading}
                  />
                )}
              />
            </Grid>

            <Grid item xs={12} sm={6}>
              <Controller
                name="location"
                control={control}
                rules={{ required: 'Location is required' }}
                render={({ field }) => (
                  <TextField
                    {...field}
                    fullWidth
                    label="Location"
                    placeholder="e.g., New York, Mumbai, London"
                    error={!!errors.location}
                    helperText={errors.location?.message}
                    disabled={loading}
                  />
                )}
              />
            </Grid>

            <Grid item xs={12}>
              <Controller
                name="function"
                control={control}
                rules={{ required: 'Function/Purpose is required' }}
                render={({ field }) => (
                  <TextField
                    {...field}
                    fullWidth
                    multiline
                    rows={3}
                    label="Function/Purpose"
                    placeholder="What is this outfit for? Describe the specific purpose or activity..."
                    error={!!errors.function}
                    helperText={errors.function?.message}
                    disabled={loading}
                  />
                )}
              />
            </Grid>

            {/* Submit Button */}
            <Grid item xs={12}>
              <Button
                type="submit"
                variant="contained"
                size="large"
                fullWidth
                disabled={loading}
                sx={{ 
                  mt: 2, 
                  py: 1.5,
                  background: 'linear-gradient(45deg, #FE6B8B 30%, #FF8E53 90%)',
                  '&:hover': {
                    background: 'linear-gradient(45deg, #FE6B8B 60%, #FF8E53 100%)',
                  }
                }}
              >
                {loading ? (
                  <>
                    <CircularProgress size={20} sx={{ mr: 1 }} />
                    Generating Your Perfect Outfit...
                  </>
                ) : (
                  'Get My Fashion Recommendation'
                )}
              </Button>
            </Grid>
          </Grid>
        </form>
      </CardContent>
    </Card>
  );
};

export default UserInputForm;