#include "TrackInstanceHelper.h"

double UTrackInstanceHelper::GetPlayheadTime(const FSequencerTrackInstanceInput& Input) {
	FMovieSceneContext context = Input.Context;
	FFrameRate fps = context.GetFrameRate();
	FFrameTime ft = context.GetTime();
	double time = fps.AsSeconds(ft);

	return time;
}