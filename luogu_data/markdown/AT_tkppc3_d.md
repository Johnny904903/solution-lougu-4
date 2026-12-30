# AT_tkppc3_d 巨大チェスボード

- 难度：提高+/省选−（difficulty=4）
- 标签：前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_tkppc3_d

## 题目描述

配点：400 点

ZRK 君在生日当天收到了一份特别的礼物——一块由 Mr.RKZ 送给他的棋盘。这块棋盘由 $H$ 行 $W$ 列的方格组成，其中每条边都与棋盘的外围边框平行或垂直。对于每一个格子，我们用 $(i, j)$ 来表示其所在的行和列。此外，棋盘的左上角格子 $(1, 1)$ 是黑色的，并排的格子颜色不同，就像棋盘的传统棋盘样式。

但是，这块棋盘的格子并不是规则的正方形。第 $i$ 行的所有格子的高度是 $a_i$，而第 $j$ 列的所有格子的宽度为 $b_j$（请参考下图，以便更好地理解这一点）。

ZRK 君收到的这块棋盘存在瑕疵，为了发泄，ZRK 君决定玩一个游戏，让自己心情平复下来。他会针对不同区域进行 $Q$ 次查询，每次查询一个左上角位于 $(px, py)$，右下角位于 $(qx, qy)$ 的矩形区域，计算出区域内「黑色矩形的总面积」减去「白色矩形的总面积」。请帮助心烦意乱的 ZRK 君计算每次查询的结果。

以下是 $a_1=7, a_2=35, a_3=5, b_1=14, b_2=9, b_3=50$ 时棋盘的一个示例图：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_tkppc3_d/0046a28cad4cbe4924991e0b9b27c3fee6207d54.png)

## 输入格式

输入将通过以下格式给出：

> $H$ $W$ $Q$ $a_1$ $a_2$ $a_3$ ... $a_H$ $b_1$ $b_2$ $b_3$ ... $b_W$ $px_1$ $py_1$ $qx_1$ $qy_1$ $px_2$ $py_2$ $qx_2$ $qy_2$ ... $px_Q$ $py_Q$ $qx_Q$ $qy_Q$

## 输出格式

输出包含 $Q$ 行。

第 $i$ 行表示左上角为 $(px_i, py_i)$，右下角为 $(qx_i, qy_i)$ 的矩形区域内「黑色矩形总面积」减去「白色矩形总面积」的计算结果。

## 样例

### 样例输入 #1

```text
3 3 2
7 35 5
14 9 50
1 1 2 2
1 1 3 2
```

### 样例输出 #1

```text
-140
-115
```

### 样例输入 #2

```text
5 5 5
1 6 15 15 7
14 11 11 5 14
3 5 5 5
2 3 3 4
1 5 3 5
4 3 4 4
2 2 4 3
```

### 样例输出 #2

```text
98
54
140
-90
0
```

## 提示

- $H, W, Q$ 的取值范围在 $1$ 到 $100,000$ 之间。
- $a_i, b_i$ 的取值在 $1$ 到 $10,000$ 之间。
- $px_i, qx_i$ 是从 $1$ 到 $H$ 且满足 $px_i \leq qx_i$ 的整数。
- $py_i, qy_i$ 是从 $1$ 到 $W$ 且满足 $py_i \leq qy_i$ 的整数。

### 小任务
小任务 1 [30 点]
- 满足 $H, W \leq 1,000$
- 满足 $Q \leq 5$

小任务 2 [120 点]
- 满足 $H, W \leq 1,000$

小任务 3 [250 点]
- 无额外限制。

 **本翻译由 AI 自动生成**

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_tkppc3_d 巨大チェスボード

- 作者：Gilbert1206（UID 1274525）
- 发布时间：2025-04-24 23:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/m73numl7

## AT_tkppc3_d 巨大チェスボード 题解

[洛谷传送门](https://www.luogu.com.cn/problem/AT_tkppc3_d) 

## 思路和做法

这道题意是给你每个区块的长和宽，让你计算出区域内黑色矩形的总面积减去白色矩形的总面积。不难发现他的每一个区块与相邻的区块颜色不同。我想到的方法有：

1. **暴力**。每次把这个区块里面的所有的按照位置算出面积后再算和。暴力此时时间会超过 $1$ 秒。
2. **前缀和**。因为每一个区块与相邻的区块颜色不同。那我们可以算出每一行和每一列当前的黑的长度有多少，其实相当于我们把黑的看成一个整体。但也需要看当前白的长度，因为有一部分是交错在白色的。此时只需要把两个部分相加一起就可以得到黑的总面积，此时时间就不会超过 $1$ 秒。

## AC code


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long //要开 long long 
int x[100005],y[100005],bx[100005],wx[100005],by[100005],wy[100005];//bx为黑长度在横线中占多少 ，wx 为白长度在横线中占多少 ，by为黑长度在竖线中占多少 ，wy 为白长度在竖线中占多少 
signed main(){
	int h,w,q;
	cin>>h>>w>>q;
	for(int i=1;i<=h;i++){
		cin>>x[i];
		if(i%2==1){
			bx[i]=bx[i-1]+x[i];
			wx[i]=wx[i-1];
		}
		else{
			bx[i]=bx[i-1];
			wx[i]=wx[i-1]+x[i];	
		}//前缀和横 
	}
	for(int i=1;i<=w;i++){
		cin>>y[i];
		if(i%2==1){
			by[i]=by[i-1]+y[i];
			wy[i]=wy[i-1];
		}
		else{
			by[i]=by[i-1];
			wy[i]=wy[i-1]+y[i];	
		}//前缀和竖 
	}
	for(int i=0;i<q;i++){
		int l,r,ll,rr;
		cin>>l>>r>>ll>>rr;
		int xx=bx[ll]-bx[l-1];
		int yy=by[rr]-by[r-1];
		int xl=wx[ll]-wx[l-1];
		int yl=wy[rr]-wy[r-1];
		//每次求区块内黑分别两块的长度 
		int ans=xx*yy+xl*yl;
		//区块中黑色部分面积 
		int all=(bx[ll]-bx[l-1]+wx[ll]-wx[l-1])*(by[rr]-by[r-1]+wy[rr]-wy[r-1]);
		//总面积 
		cout<<ans-(all-ans)<<endl;
		//黑色部分面积 - (总面积 - 黑色部分面积 = 白色部分面积)
	}
    return 0;
}

```


[AC记录](https://atcoder.jp/contests/tkppc3/submissions/65172377)

---

### 题解 2：题解：AT_tkppc3_d 巨大チェスボード

- 作者：RioFutaba（UID 570086）
- 发布时间：2025-08-12 10:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lqtzupwd

显然可以把这个网格看成 $H \times W$ 的二维数组，数组的值为一个格子的面积，然后前缀和就能拿到部分分。

要做到满分，需要一种更高效的计算面积的方式。考虑样例：
![](https://cdn.luogu.com.cn/upload/image_hosting/a0sta399.png)

计算 `1 1 3 2` 的答案。我们可以发现，黑色部分的面积 $=14 \times (7+5)+9 \times 35$，也就是这个区间上边缘黑色的长度乘上这个区间左边缘黑色的长度，再加上它上边缘白色的长度乘上左边缘白色的长度。

用前缀和记录行和列的数字总和和黑色部分的总和就行了。

```cpp
#include <cstdio>

#define ll long long
const int maxH=1e5+5;
int H,W,Q;
ll a[maxH],b[maxH],ba[maxH],bb[maxH];
int main(){
    scanf("%d%d%d",&H,&W,&Q);
    for(int i=1;i<=H;i++)
        scanf("%lld",&a[i]),ba[i]=ba[i-1]+(i&1)*a[i],a[i]+=a[i-1];
    for(int i=1;i<=W;i++)
        scanf("%lld",&b[i]),bb[i]=bb[i-1]+(i&1)*b[i],b[i]+=b[i-1];
    while(Q--){
        int px,py,qx,qy;
        scanf("%d%d%d%d",&px,&py,&qx,&qy);
        ll all=(a[qx]-a[px-1])*(b[qy]-b[py-1]);
        ll black1=(ba[qx]-ba[px-1])*(bb[qy]-bb[py-1]);
        ll black2=((a[qx]-a[px-1])-(ba[qx]-ba[px-1]))*((b[qy]-b[py-1])-(bb[qy]-bb[py-1]));
        printf("%lld\n",black1+black2-(all-black1-black2));
    }
    return 0;
}
```

---

