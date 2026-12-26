# Implement Triplet Loss

Imagine searching for a song using a short audio clip. The clip is the **anchor**, another recording of the same song is the **positive**, and a different song is the **negative**. Triplet loss rewards an embedding in which the positive is closer to the anchor by a specified margin.

## The margin is measured in squared distance

For two embedding vectors $x$ and $y$ with $D$ coordinates, this exercise uses squared Euclidean distance.

$$
d(x,y)=\sum_{j=1}^{D}(x_j-y_j)^2
$$

With anchor $a$, positive $p$ and negative $n$, the separation is the gap between their squared distances from the anchor.

$$
g=d(a,n)-d(a,p)
$$

The margin $m$ sets the desired gap. If the gap is already at least $m$, the triplet contributes zero. Otherwise its loss is the amount still missing.

$$
L=\max(0,m-g)
$$

## Why taking a square root changes the result

On a number line, place the anchor at 0, the positive at 2 and the negative at 3. The squared distances are 4 and 9, giving a gap of 5. With a margin of 3, the triplet already meets the requirement.

The ordinary distances would have been 2 and 3, giving a gap of only 1 and a loss of 2. Both measures rank the positive first, but the size of the gap determines whether learning continues.

## Which triplets still contribute?

Keep the anchor at 0 and the positive at 2. With the same margin of 3, a negative at 2.5 gives a squared distance of 6.25. It ranks behind the positive, yet the gap of 2.25 falls short by 0.75. This is a **semi-hard** triplet.

A negative at 1 is closer than the positive. Its gap is $1-4=-3$, so its loss is 6. This is a **hard** triplet. Training on easy triplets alone would leave the model with no signal to improve.

## How the anchor moves

For a triplet with positive loss, the gradient with respect to the anchor is $2(n-p)$. With the other embeddings fixed, a descent step moves the anchor in the direction $p-n$. In the semi-hard example the anchor moves left, farther from both points. The squared distance to the negative grows faster, so the gap increases. Once the margin is exceeded the loss is flat. In a batch, every triplet contributes to the mean, including those with zero loss.