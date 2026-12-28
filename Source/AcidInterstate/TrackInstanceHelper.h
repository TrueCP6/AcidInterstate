#pragma once

#include "CoreMinimal.h"
#include "Kismet/BlueprintFunctionLibrary.h"
#include "SequencerTrackInstanceBP.h"
#include "TrackInstanceHelper.generated.h"

UCLASS()
class ACIDINTERSTATE_API UTrackInstanceHelper : public UBlueprintFunctionLibrary
{
	GENERATED_BODY()
public:
	UFUNCTION(BlueprintPure, Category="Acid")
	static double GetPlayheadTime(const FSequencerTrackInstanceInput& Input);
};
