// Randomly rotate hero background videos on each page load
(function() {
    function randomizeHeroVideo() {
        try {
            const contentScript = document.getElementById('ssgContent');
            if (!contentScript) {
                console.log('ssgContent not found');
                return;
            }

            const data = JSON.parse(contentScript.textContent);

            // Find the homeHero slice
            const heroSlice = data.slices?.find(s => s._type === 'homeHero');
            if (!heroSlice || !heroSlice.heroMedia) {
                console.log('No hero videos found');
                return;
            }

            // Array of available hero videos
            const availableVideos = [
                'assets/video/BoltScene.mp4',
                'assets/video/CopperheadScene.mp4',
                'assets/video/DiveLDScene.mp4',
                'assets/video/DiveXLScene.mp4',
                'assets/video/FuryScene.mp4',
                'assets/video/MenaceIScene.mp4',
                'assets/video/MenaceTScene.mp4',
                'assets/video/MenaceXScene.mp4',
                'assets/video/MenaceZScene.mp4',
                'assets/video/SentryScene.mp4'
            ];

            // Randomly select a video
            const randomVideo = availableVideos[Math.floor(Math.random() * availableVideos.length)];

            console.log(`Randomly selected hero video: ${randomVideo}`);

            // Update the hero media with the random video
            if (heroSlice.heroMedia[0] && heroSlice.heroMedia[0].video) {
                // Update the path in the optimized video asset
                if (heroSlice.heroMedia[0].video.asset.optimized &&
                    heroSlice.heroMedia[0].video.asset.optimized[0]) {
                    heroSlice.heroMedia[0].video.asset.optimized[0].asset.path = randomVideo;
                }
                // Also update original path if it exists
                if (heroSlice.heroMedia[0].video.asset.path) {
                    heroSlice.heroMedia[0].video.asset.path = randomVideo;
                }
            }

            // Keep only the first video entry (no carousel)
            if (heroSlice.heroMedia.length > 1) {
                heroSlice.heroMedia = [heroSlice.heroMedia[0]];
            }

            // Update the script content with modified JSON
            contentScript.textContent = JSON.stringify(data);

        } catch (e) {
            console.error('Error randomizing hero video:', e);
        }
    }

    // Run immediately - must happen before framework initializes
    randomizeHeroVideo();
})();
