# AT_abc258_f [ABC258F] Main Street

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc258_f

## 题目描述

在 $xy$ 平面上，AtCoder 王国的道路由所有整数 $n$ 的直线 $x=n$ 以及直线 $y=n$ 组成。其中，所有整数 $n$ 的直线 $x=Bn$ 以及直线 $y=Bn$ 被称为大通道。

高桥君在 $(x, y)$ 位置时，可以移动到 $(x, y-1)$、$(x, y+1)$、$(x+1, y)$ 或 $(x-1, y)$。每次移动，如果沿着大通道移动，则花费 $1$ 秒，否则花费 $K$ 秒。

请你求出高桥君从 $(S_x, S_y)$ 移动到 $(G_x, G_y)$ 的最短时间。

本题包含 $T$ 组测试数据。

## 输入格式

输入以如下格式从标准输入读入。

> $T$  
> $\mathrm{testcase}_1$  
> $\mathrm{testcase}_2$  
> $\vdots$  
> $\mathrm{testcase}_T$

每组测试数据格式如下：

> $B\ K\ S_x\ S_y\ G_x\ G_y$

## 输出格式

输出 $T$ 行，第 $i$ 行输出第 $i$ 组测试数据的答案。

## 样例

### 样例输入 #1

```text
4
3 4 2 2 4 4
5 6 2 3 2 3
1 1000000000 0 0 1000000000 1000000000
1000000000 1000000000 500000000 500000000 1000000000 1000000000
```

### 样例输出 #1

```text
10
0
2000000000
500000000500000000
```

### 样例输入 #2

```text
10
928184439 674654465 203937094 186855052 851783856 805293696
55480262 448852233 823161539 786348805 550018803 322680316
891870741 235679524 32164572 497841190 620600021 96487871
321502816 428964257 499656016 521484999 717623189 824784374
144040837 680268887 76238777 371138006 350230937 78690135
768922620 799628518 403830696 60449731 218880692 88319939
482031503 121412614 472330444 284479575 949635609 427232765
389524418 132987043 656496997 678732442 23028233 488463974
857778764 629964237 714551548 739330018 579247790 874251485
461612428 535402609 555160129 833592114 44418273 287363785
```

### 样例输出 #2

```text
177606591118701316
6205925075792263
30320747646118343
84136273267803188
83764071874751489
118960470930399064
2929499649126153
16403238161749820
84995699148879437
71771264361119335
```

## 提示

### 限制条件

- $1 \leq T \leq 2 \times 10^5$
- $1 \leq B, K \leq 10^9$
- $0 \leq S_x, S_y, G_x, G_y \leq 10^9$
- 所有输入均为整数。

### 样例解释 1

对于第 $1$ 组测试数据，可以从 $(2,2)$ 移动到 $(2,3)$，花费 $4$ 秒；再从 $(2,3)$ 移动到 $(4,3)$，花费 $2$ 秒；最后从 $(4,3)$ 移动到 $(4,4)$，花费 $4$ 秒。总共需要 $10$ 秒，无法更快，因此答案为 $10$。对于第 $2$ 组测试数据，起点就是 $(G_x, G_y)$，所以答案为 $0$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：AT_abc258_f [ABC258F] Main Street 题解

- 作者：Linurve10（UID 740333）
- 发布时间：2024-03-03 20:57
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/bt8lk6el

### 题意：

你要在平面直角坐标系中行走，每一步可以上下左右四个方向任意移动 $1$，耗时 $k$ 秒。特别地，存在若干条快速通道，若该步起点和终点均满足 $x \equiv 0 \pmod{B}$ 或 $y \equiv 0 \pmod{B}$，则认为该步是在快速通道上进行，仅需耗时 $1$ 秒。询问从 $(S_x, S_y)$ 到 $(G_x, G_y)$ 最少需要多少秒。存在多组数据。

### 思路：

看这个题第一眼没什么思路，先尝试画个图。

![](https://cdn.luogu.com.cn/upload/image_hosting/2xpd5p3x.png)

不难发现可以分类讨论。  
首先有两种基本情况：
- 走通道
- 不走通道

对于走通道这种情况，我们可以分别枚举起点和终点向上、下、左、右的哪一个方向走到达快速通道的距离最短，然后将过起点或终点作垂直于距离最短的快速通道的垂线段的垂足的平面距离与两条垂线段的长度乘以 $k$ 的值相加，即可得到走通道的最短时间。再将这个时间与不走通道的最短时间取个最小值即可。

对于不走通道这种情况，我们可以直接计算，注意特判一下起点和终点都在同一行或同一列的快速通道上的情况即可。

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
int T,b,k,sx,sy,gx,gy;
int dis(int x_1,int y_1,int x_2,int y_2){
    if(x_1%b==0&&x_2%b==0&&y_1/b==y_2/b) return min(abs(x_1-x_2)+min(y_1%b+y_2%b,b*2-y_1%b-y_2%b),abs(y_1-y_2)+abs(x_1-x_2)*k);
    swap(x_1,y_1),swap(x_2,y_2);
    if(x_1%b==0&&x_2%b==0&&y_1/b==y_2/b) return min(abs(x_1-x_2)+min(y_1%b+y_2%b,b*2-y_1%b-y_2%b),abs(y_1-y_2)+abs(x_1-x_2)*k);
    return abs(x_1-x_2)+abs(y_1-y_2);
}
signed main(){
    scanf("%lld",&T);
    while(T--){
        scanf("%lld%lld%lld%lld%lld%lld",&b,&k,&sx,&sy,&gx,&gy);
        if(sx==gx&&sy==gy) printf("0\n");
        else{
            int res=dis(sx,sy,gx,gy)*k;
            int sup=(sy/b+1)*b,sdo=sy/b*b;
            int sri=(sx/b+1)*b,sle=sx/b*b;
            int gup=(gy/b+1)*b,gdo=gy/b*b;
            int gri=(gx/b+1)*b,gle=gx/b*b;
            res=min(res,dis(sx,sup,gx,gup)+(sup-sy)*k+(gup-gy)*k);//起点向上终点向上
            res=min(res,dis(sx,sup,gx,gdo)+(sup-sy)*k+(gy-gdo)*k);//起点向上终点向下
            res=min(res,dis(sx,sup,gle,gy)+(sup-sy)*k+(gx-gle)*k);//起点向上终点向左
            res=min(res,dis(sx,sup,gri,gy)+(sup-sy)*k+(gri-gx)*k);//起点向上终点向右
            res=min(res,dis(sx,sdo,gx,gup)+(sy-sdo)*k+(gup-gy)*k);//起点向下终点向上
            res=min(res,dis(sx,sdo,gx,gdo)+(sy-sdo)*k+(gy-gdo)*k);//起点向下终点向下
            res=min(res,dis(sx,sdo,gle,gy)+(sy-sdo)*k+(gx-gle)*k);//起点向下终点向左
            res=min(res,dis(sx,sdo,gri,gy)+(sy-sdo)*k+(gri-gx)*k);//起点向下终点向右
            res=min(res,dis(sle,sy,gx,gup)+(sx-sle)*k+(gup-gy)*k);//起点向左终点向上
            res=min(res,dis(sle,sy,gx,gdo)+(sx-sle)*k+(gy-gdo)*k);//起点向左终点向下
            res=min(res,dis(sle,sy,gle,gy)+(sx-sle)*k+(gx-gle)*k);//起点向左终点向左
            res=min(res,dis(sle,sy,gri,gy)+(sx-sle)*k+(gri-gx)*k);//起点向左终点向右
            res=min(res,dis(sri,sy,gx,gup)+(sri-sx)*k+(gup-gy)*k);//起点向右终点向上
            res=min(res,dis(sri,sy,gx,gdo)+(sri-sx)*k+(gy-gdo)*k);//起点向右终点向下
            res=min(res,dis(sri,sy,gle,gy)+(sri-sx)*k+(gx-gle)*k);//起点向右终点向左
            res=min(res,dis(sri,sy,gri,gy)+(sri-sx)*k+(gri-gx)*k);//起点向右终点向右
            printf("%lld\n",res);
        }
    }
    return 0;
}
```

---

### 题解 2：ABC258F 题解

- 作者：Gaode_Sean（UID 486484）
- 发布时间：2022-11-28 21:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7sgs2ymt

![](https://cdn.luogu.com.cn/upload/image_hosting/26eybllp.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

这题有两种最基本的情况：走通道和不走通道。

对于走通道，从出发点到通道的的走法只有上图所示的 $4$ 种，证明平凡。那么我们枚举出发点和结束点分别是走上、下、左、右中的哪个方向，一共有 $4 \times 4=16$ 种走法。最后将答案取最小值。

对于不走通道，直接计算步数即可。

## AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int T;
ll v,k,sx,sy,gx,gy,a[4],b[4],c[4],d[4],ans;
int main()
{
	scanf("%d",&T);
	while(T--)
	{
		scanf("%lld%lld%lld%lld%lld%lld",&v,&k,&sx,&sy,&gx,&gy);
		if(sx>gx) swap(sx,gx),swap(sy,gy);
		ans=((ll)(abs(sx-gx))+(ll)(abs(sy-gy)))*k;
	    a[0]=a[1]=sx,a[2]=sx/v*v,a[3]=a[2]+v;
	    b[0]=sy/v*v,b[1]=b[0]+v,b[2]=b[3]=sy;
	    c[0]=c[1]=gx,c[2]=gx/v*v,c[3]=c[2]+v;
	    d[0]=gy/v*v,d[1]=d[0]+v,d[2]=d[3]=gy;
	    for(int i=0;i<4;i++)
		{
			for(int j=0;j<4;j++)
			{
				ll cnt=(abs(sx-a[i])+abs(sy-b[i])+abs(gx-c[j])+abs(gy-d[j]))*k;
		        if(a[i]%v==0&&c[j]%v==0&&b[i]/v==d[j]/v)
		        {
		        	if(a[i]==c[j]) cnt+=abs(b[i]-d[j]);
		        	else cnt+=abs(a[i]-c[j])+min(b[i]%v+d[j]%v,2*v-b[i]%v-d[j]%v);
				}
				else if(b[i]%v==0&&d[j]%v==0&&a[i]/v==c[j]/v)
				{
					if(b[i]==d[j]) cnt+=abs(a[i]-c[j]);
					else cnt+=abs(b[i]-d[j])+min(a[i]%v+c[j]%v,2*v-a[i]%v-c[j]%v);
				} 
				else cnt+=abs(a[i]-c[j])+abs(b[i]-d[j]);
		        ans=min(ans,cnt);
		    }
		}
		printf("%lld\n",ans);
	}
    return 0;	
}
```

---

### 题解 3：题解：AT_abc258_f [ABC258F] Main Street

- 作者：Qing_Niao（UID 378467）
- 发布时间：2024-05-05 19:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ubnyf94g

看之前：这不是一个下位黄吗？写完之后：这题评紫都不过分了……后来：算了还是评蓝合适。

首先考虑计算答案。容易发现，若不选择经过快速通道，则答案的贡献为 $k$ 乘以两点之间的曼哈顿距离。若选择经过快速通道，则起点和终点都分别有 $4$ 种不同的方向（上、下、左、右）用最快的速度来到快速通道。所以分 $17$ 种情况就做完了这个题目，这就是 $2300+$ 吗？

这样配得起这个题的 $2300+$ 吗？

事实上这个题目还有一个非常恶心的细节需要考虑。

[![pkAXNFI.png](https://s21.ax1x.com/2024/05/05/pkAXNFI.png)](https://imgse.com/i/pkAXNFI)

注：链接无误。在机房都可以看。

此时 $k=3$。若想要从 A 点经过快速通道到达 B 点，并不能直接通过直线 $y=2$ 到达（不是快速通道）。此时有两种不同的情况：

1. 走上面 $y=3$ 的绿色横线。
2. 走下面 $y=0$ 的紫色横线。

需要分类讨论求 $\min$。列的情况同理。

问题是如何判定这样的情况。因为行和列同理，所以只考虑同一行的情况即可。

容易发现，通过这些横线可以将平面分成若干多块。容易发现，若两个点不在同一列，且都在这些直线分成的同一个块（横线上的点不算）内，则就必须绕行。否则就必须不绕行。

这个地方如何实现？

考虑将每两个横线之间的所有点和每一条横线上的点分别看做一个块。为了方便实现，设三条相邻的横线 $p_1,p_2,p_3$ 之间，$p_1\sim p_2$ 的块的编号为 $x$，$p_2\sim p_3$ 的块的编号为 $x+1$。则令 $p_2$ 的编号为 $x+0.5$，$p_1$ 的编号为 $x-0.5$，$p_3$ 的编号为 $x+1.5$，以此类推。

这一类情况可以通过一个函数来实现。具体的代码实现：

```cpp
double id(int x, int b) {
    if (x % b == 0) return x / b - 0.5;
    else return x / b;
}
int del(int x, int y, int xx, int yy) { // 求两个坐标点通过快速通道最少要走多远
    if (id(x, b) != id(xx, b) && id(y, b) != id(yy, b) || x == xx && x % b == 0 || y == yy && y % b == 0)
        return abs(x - xx) + abs(y - yy);
    else {
        if (abs(x - xx) < b) {
            int shang = abs(y - yy) + abs(x - pre(x)) + abs(xx - pre(xx));
            int xia = abs(y - yy) + abs(nxt(x) - x) + abs(nxt(xx) - xx);
            return min(shang, xia);
        } else {
            int shang = abs(x - xx) + abs(y - pre(y)) + abs(yy - pre(yy));
            int xia = abs(x - xx) + abs(nxt(y) - y) + abs(nxt(yy) - yy);
            return min(shang, xia);
        }
    }
}
```

其实还有一个问题，就是如何计算一个点上方 / 下方最近的横线。这个可以用一个二分来实现。特殊的，除法是向 $0$ 取整，所以为了防止二分的时候出现负数，应当对当前的值加上一个 $b$ 特别大的倍数以让所有的值均为正数。

因为 $17$ 种分讨会大量且重复的求距离一个点上方 / 下方最近的横线，所以应当提前预处理出这些横线的值，否则会 `TLE`。

最后一点。一定记着开 `long long`。

从下午四点开题到晚上七点过题，去掉中间去吃饭的半个小时共计用 $150$ 分钟，最终通过了这个题目。还是太逊了。

```cpp
#pragma GCC optimize(3)
#include <bits/stdc++.h>
#define dbg cerr << "Debug: "
#define int long long
using namespace std;
int b, k, sx, sy, tx, ty;
int pre(int x) {
    int l = x - 2 * b, r = x, best = -1;
    while (l <= r) {
        int mid = l + r >> 1;
        if ((mid + b * 233) / b != (x + b * 233) / b) best = mid, l = mid + 1;
        else r = mid - 1;
    }
    return best + 1;
}
int nxt(int x) {
	int l = x, r = x + 2 * b, best = -1;
    if (x % b == 0) return x;
	while (l <= r) {
		int mid = l + r >> 1;
		if ((mid + b * 233) / b != (x + b * 233) / b) best = mid, r = mid - 1;
		else l = mid + 1;
	}
	return best;
}
double id(int x, int b) {
    if (x % b == 0) return x / b - 0.5;
    else return x / b;
}
int del(int x, int y, int xx, int yy) {
    if (id(x, b) != id(xx, b) && id(y, b) != id(yy, b) || x == xx && x % b == 0 || y == yy && y % b == 0)
        return abs(x - xx) + abs(y - yy);
    else {
        if (abs(x - xx) < b) {
            int shang = abs(y - yy) + abs(x - pre(x)) + abs(xx - pre(xx));
            int xia = abs(y - yy) + abs(nxt(x) - x) + abs(nxt(xx) - xx);
            return min(shang, xia);
        } else {
            int shang = abs(x - xx) + abs(y - pre(y)) + abs(yy - pre(yy));
            int xia = abs(x - xx) + abs(nxt(y) - y) + abs(nxt(yy) - yy);
            return min(shang, xia);
        }
    }
}
signed main() {
//    freopen("test_20.in", "r", stdin);
//    freopen("test_20.out", "w", stdout);
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    int T;
    cin >> T;
    while (T--) {
        cin >> b >> k >> sx >> sy >> tx >> ty;
        int d[17];
        d[0] = k * (abs(sx - tx) + abs(sy - ty));
        int PRESX = pre(sx), PRETX = pre(tx), PRESY = pre(sy), PRETY = pre(ty);
        int NXTSX = nxt(sx), NXTTX = nxt(tx), NXTSY = nxt(sy), NXTTY = nxt(ty);
        d[1] = k * abs(sx - PRESX) + k * abs(tx - PRETX) + del(PRESX, sy, PRETX, ty);
        d[2] = k * abs(sy - PRESY) + k * abs(tx - PRETX) + del(sx, PRESY, PRETX, ty);
        d[3] = k * abs(NXTSX - sx) + k * abs(tx - PRETX) + del(NXTSX, sy, PRETX, ty);
        d[4] = k * abs(NXTSY - sy) + k * abs(tx - PRETX) + del(sx, NXTSY, PRETX, ty);
        d[5] = k * abs(sx - PRESX) + k * abs(ty - PRETY) + del(PRESX, sy, tx, PRETY);
        d[6] = k * abs(sy - PRESY) + k * abs(ty - PRETY) + del(sx, PRESY, tx, PRETY);
        d[7] = k * abs(NXTSX - sx) + k * abs(ty - PRETY) + del(NXTSX, sy, tx, PRETY);
        d[8] = k * abs(NXTSY - sy) + k * abs(ty - PRETY) + del(sx, NXTSY, tx, PRETY);
        d[9] = k * abs(sx - PRESX) + k * abs(NXTTX - tx) + del(PRESX, sy, NXTTX, ty);
        d[10] = k * abs(sy - PRESY) + k * abs(NXTTX - tx) + del(sx, PRESY, NXTTX, ty);
        d[11] = k * abs(NXTSX - sx) + k * abs(NXTTX - tx) + del(NXTSX, sy, NXTTX, ty);
        d[12] = k * abs(NXTSY - sy) + k * abs(NXTTX - tx) + del(sx, NXTSY, NXTTX, ty);
        d[13] = k * abs(sx - PRESX) + k * abs(NXTTY - ty) + del(PRESX, sy, tx, NXTTY);
        d[14] = k * abs(sy - PRESY) + k * abs(NXTTY - ty) + del(sx, PRESY, tx, NXTTY);
        d[15] = k * abs(NXTSX - sx) + k * abs(NXTTY - ty) + del(NXTSX, sy, tx, NXTTY);
        d[16] = k * abs(NXTSY - sy) + k * abs(NXTTY - ty) + del(sx, NXTSY, tx, NXTTY);
        cout << *min_element(d, d + 17) << '\n';
    }
    return 0;
}
```

最后：因为样例 $2$ 的数据太大不好调，附赠 ATcoder 的 Test20 供调试。数据见[题目附件](https://www.luogu.com.cn/problem/U429136)。

---

### 题解 4：题解：AT_abc258_f [ABC258F] Main Street

- 作者：hyc42（UID 969322）
- 发布时间：2025-10-22 14:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2fyua088

## 前置
[传送门(luogu)](https://www.luogu.com.cn/problem/AT_abc258_f)

[传送门(AT)](https://atcoder.jp/contests/abc258/tasks/abc258_f)

## 题目大意

在平面直角坐标系中，所有直线 $x=n$ 和 $y=n$（$n$ 为整数）都是道路。其中，直线 $x=Bn$ 和 $y=Bn$ 被称为大通道。

高桥君可以从 $(x,y)$ 移动到相邻的四个点 $(x\pm1,y)$ 或 $(x,y\pm1)$：

- 如果沿着大通道移动，花费 $1$ 秒；

- 否则花费 $K$ 秒。

求从 $(S_x,S_y)$ 到 $(G_x,G_y)$ 的最短时间。
## 解题思路
如果不利用大通道，直接曼哈顿距离移动，花费时间为：$dis=|S_x−G_x|+|S_y−G_y|,time=dis\times K$。

对于起点 $(S_x,S_y)$，找到它上下左右四个方向最近的大通道：

1. 上方大通道：$y=\lceil\frac{S_y}{B}\rceil\times B$；
2. 下方大通道：$y=\lfloor\frac{S_y}{B}\rfloor\times B$；
3. 左方大通道：$x=\lfloor\frac{S_x}{B}\rfloor\times B$；
4. 右方大通道：$x=\lceil\frac{S_x}{B}\rceil\times B$。

同样对终点也找到四个方向最近的大通道。

枚举所有可能的组合：

起点连接到哪个大通道（上下左右 4 种）加上终点连接到哪个大通道上下左右 4 种）一共 $4\times 4=16$ 种情况。

对于每种情况：

- 计算从起点到大通道的时间（非大通道部分 $\times K$）；

- 计算在大通道上移动的时间（大通道部分 $\times 1$）；

- 计算从大通道到终点的时间（非大通道部分 $\times K$）。

### 特殊情况处理

当起点和终点在同一大通道区域时，dis 函数（见 Code）会特殊处理：

- 如果两点都在垂直大通道上且在同一水平区域，可以选择直接垂直移动或绕行；

- 如果两点都在水平大通道上且在同一垂直区域，可以选择直接水平移动或绕行。

dis 函数计算两点在大通道上的最短移动距离，考虑了：

- 直接移动以及绕行（当两点在同一大通道区域时）。

总体复杂度为 $O(16\times T)$。

## Code
```cpp
int dis(int x1,int y1,int x2,int y2){
    // 两点都在垂直大通道上且在同一水平区域
    if(x1%b==0&&x2%b==0&&y1/b==y2/b)
        return min(abs(x1-x2)+min(y1%b+y2%b,b*2-y1%b-y2%b),abs(y1-y2)+abs(x1-x2)*k);
    // 交换坐标，检查是否都在水平大通道上且在同一垂直区域  
    swap(x1,y1),swap(x2,y2);
    if(x1%b==0&&x2%b==0&&y1/b==y2/b)
        return min(abs(x1-x2)+min(y1%b+y2%b,b*2-y1%b-y2%b),abs(y1-y2)+abs(x1-x2)*k);
    // 一般情况：曼哈顿距离
    return abs(x1-x2)+abs(y1-y2);
}
```

---

### 题解 5：题解：AT_abc258_f [ABC258F] Main Street

- 作者：Death_Cai（UID 917375）
- 发布时间：2025-10-22 15:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/879jp9o0

# AT_abc258_f [ABC258F] Main Street 题解

## 题目大意

在 $xy$ 平面上，有普通的道路（所有整数坐标的直线）和大通道（所有 $B$ 的整数倍坐标的直线）。从 $(x, y)$ 可以移动到相邻的四个位置，如果沿着大通道移动花费 $1$ 秒，否则花费 $K$ 秒。求从 $(S_x, S_y)$ 到 $(G_x, G_y)$ 的最短时间。

## 思路：枚举

观察发现，任何利用大通道的路径都可以分解为三个部分：
1. 从起点到最近的大通道入口点（走非大通道）
2. 在大通道系统中移动（代价低）
3. 从大通道出口点到终点（走非大通道）

因此，我们只需要考虑起点和终点周围的有限个关键点。

## 主要思想


对于每个点，计算它周围最近的 $4$ 个大通道入口点：
   - 水平方向：左边和右边最近的大通道
   - 垂直方向：下边和上边最近的大通道

我们可以枚举起点周围的 $4$ 个关键点和终点周围的 $4$ 个关键点的所有组合（共 $16$ 种情况），计算每种路径的总代价。

对于两个关键点之间的移动，考虑两种走法：
   - 如果它们在同一段大通道上，可以沿着大通道走
   - 否则走曼哈顿距离

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e5+5;
int t,B,K,sx,sy,gx,gy;
int dis(int x1,int y1,int x2,int y2){// 计算两个关键点之间的最短时间
    // 如果两点在同一水平大通道的同一段内
    if(x1%B==0&&x2%B==0&&y1/B==y2/B)
        return min(abs(x1-x2)+min(y1%B+y2%B,B*2-y1%B-y2%B),abs(y1-y2)+abs(x1-x2)*K);
    // 交换坐标，检查垂直方向
    swap(x1,y1),swap(x2,y2);
    if(x1%B==0&&x2%B==0&&y1/B==y2/B)
        return min(abs(x1-x2)+min(y1%B+y2%B,B*2-y1%B-y2%B),abs(y1-y2)+abs(x1-x2)*K);
    return abs(x2-x1)+abs(y2-y1);
}
void solve(){
    cin>>B>>K>>sx>>sy>>gx>>gy;
    if(sx==gx&&sy==gy){cout<<"0\n";return ;}
    int ans=(abs(gx-sx)+abs(gy-sy))*K;
    int sd=sy/B*B,su=(sy/B+1)*B,sl=sx/B*B,sr=(sx/B+1)*B;
    int gd=gy/B*B,gu=(gy/B+1)*B,gl=gx/B*B,gr=(gx/B+1)*B;//u-up,d-down,r-left,r=right
    ans=min({ans,
             dis(sx,su,gx,gu)+(su-sy)*K+(gu-gy)*K,//up-up
             dis(sx,su,gx,gd)+(su-sy)*K+(gy-gd)*K,//up-down
             dis(sx,su,gl,gy)+(su-sy)*K+(gx-gl)*K,//up-left
             dis(sx,su,gr,gy)+(su-sy)*K+(gr-gx)*K,//up-right
             dis(sx,sd,gx,gu)+(sy-sd)*K+(gu-gy)*K,//down-up
             dis(sx,sd,gx,gd)+(sy-sd)*K+(gy-gd)*K,//down-down
             dis(sx,sd,gl,gy)+(sy-sd)*K+(gx-gl)*K,//down-left
             dis(sx,sd,gr,gy)+(sy-sd)*K+(gr-gx)*K,//down-right
             dis(sl,sy,gx,gu)+(sx-sl)*K+(gu-gy)*K,//left-up
             dis(sl,sy,gx,gd)+(sx-sl)*K+(gy-gd)*K,//left-down
             dis(sl,sy,gl,gy)+(sx-sl)*K+(gx-gl)*K,//left-left
             dis(sl,sy,gr,gy)+(sx-sl)*K+(gr-gx)*K,//left-right
             dis(sr,sy,gx,gu)+(sr-sx)*K+(gu-gy)*K,//right-up
             dis(sr,sy,gx,gd)+(sr-sx)*K+(gy-gd)*K,//right-down
             dis(sr,sy,gl,gy)+(sr-sx)*K+(gx-gl)*K,//right-left
             dis(sr,sy,gr,gy)+(sr-sx)*K+(gr-gx)*K //right-right
            });
    cout<<ans<<"\n";
}
signed main(){
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>t;
    while(t--)solve();
	return 0;
}
```

感谢阅读。

---

### 题解 6：题解：AT_abc258_f [ABC258F] Main Street

- 作者：Motonic_queues（UID 758264）
- 发布时间：2025-07-20 18:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cab7n3e4

## 题目大意
题目说的很清楚了。  

## 思路分析
很神人的一道题。  

总之先考虑最优路径**可能**长什么样。  
首先，我们肯定会尽可能希望多走主干线，因此，我们绝大部分的移动应该都是在主干线上进行的。  
其次，我们希望少走回头路，原因是很明了的。  

然后，我们就会发现上面两条在很多情况下是冲突的，但我们没有办法去选择某一项。  
于是分讨开始了。  

手玩一下可以发现，我们的移动可以分为 $3$ 个阶段：
1. 进入主干线
2. 在主干线上移动
3. 离开主干线

因此，可以考虑找出**在主干线上移动的起点和终点**，上面的三个部分都与这个有关。  

以及，我们还会发现，把起点和终点交换并不会影响答案，所以阶段 $1$ 和阶段 $3$ 是等价的，可以一起讨论。  

考虑现在我们在一个被主干线围起来的框里，现在我们要移动到框上，怎样最快？  

小学生都知道，垂直地走肯定是最快的。  

于是，我们可以找到 $4$ 个垂足，同样，在终点处也找到 $4$ 个垂足。考虑组合起来的 $16$ 种路径，路径的长度就是垂足的曼哈顿距离。然后，再考虑走起点到终点的直接路径，统共 $17$ 种情况，取最小值即可。

如果只是这样，那我不会说这道题很神人。  
现在考虑下面的情况：  
![](https://cdn.luogu.com.cn/upload/image_hosting/spyxapcf.png)

即，两个点所在的框垂直对齐。  

不妨认为下面的是起点，上面的是终点，  
我们会发现对于“起点”往上走，“终点”也往上走的情况，路径长度根本不是曼哈顿距离！  
这时最短路径是这样的：  

起点 向右 向上 向左 终点。  

因为走了回头路，所以不能用原来的方式计算。
而且，像这样被“卡住”的情况还有 $3$ 种。  
不止如此，对于起点终点所在的框水平对齐的情况，同样有 $4$ 种要走回头路的场景。  

只要再分讨，应该就能过了吧。  

实则不然，看看下面的两个情况：  
![](https://cdn.luogu.com.cn/upload/image_hosting/ikzjrsjo.png)
![](https://cdn.luogu.com.cn/upload/image_hosting/oaawmn7z.png)

はい，如果两个垂足实际上在同一条主干线上的话，它们之间的距离仍然可以用曼哈顿距离算。  
这个看似简单的结论让我调了 $1$h。  

红温了。  

## Talk is cheap,show me the code  
代码就当成是我对这道题的怨恨吧，其实没有太多放出来的必要。  

```cpp
#include<bits/stdc++.h>
#define int long long
#define inf 1000000000000000000
using namespace std;
		
int T,B,K,Sx,Sy,Gx,Gy,ans;
int SUx,SUy,SLx,SLy,SDx,SDy,SRx,SRy,SU,SL,SD,SR;
int GUx,GUy,GLx,GLy,GDx,GDy,GRx,GRy,GU,GL,GD,GR;
		
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin>>T;
	while(T--){
		cin>>B>>K>>Sx>>Sy>>Gx>>Gy;
		if(Sy>0){
			SD=(Sy/B)*B;
			SU=SD+B;
		}else{
			SU=(Sy/B)*B;
			SD=SU-B;
		}
		if(Sx>0){
			SL=(Sx/B)*B;
			SR=SL+B;
		}else{
			SR=(Sx/B)*B;
			SL=SR-B;
		}
		SUx=SDx=Sx,SUy=SU,SDy=SD;
		SRy=SLy=Sy,SRy=SR,SLy=SL;
		
		if(Gy>0){
			GD=(Gy/B)*B;
			GU=GD+B;
		}else{
			GU=(Gy/B)*B;
			GD=GU-B;
		}
		if(Gx>0){
			GL=(Gx/B)*B;
			GR=GL+B;
		}else{
			GR=(Gx/B)*B;
			GL=GR-B;
		}
		GUx=GDx=Gx,GUy=GU,GDy=GD;
		GRy=GLy=Gy,GRy=GR,GLy=GL;//(SL==GL?inf:)
		ans=min({
			(abs(Gx-Sx)+abs(Gy-Sy))*K,
			
	SL==GL?abs(SU-Sy)*K+((SU==GU)?abs(Sx-Gx):min({abs(SL-Sx)+abs(GL-Gx),abs(SR-Sx)+abs(GR-Gx)}))+abs(GU-SU)+abs(GU-Gy)*K:/*|*/abs(SU-Sy)*K+abs(Gx-Sx)+abs(GU-SU)+abs(GU-Gy)*K,//庆历四年春，藤子京谪守巴陵郡，越明年政通人和，百废俱兴，乃重修岳阳楼，增其旧制，刻唐贤今人诗赋于其上，嘱予作文以记之
	SL==GL?abs(SU-Sy)*K+((SU==GD)?abs(Gx-Sx):min({abs(SL-Sx)+abs(GL-Gx),abs(SR-Sx)+abs(GR-Gx)}))+abs(GD-SU)+abs(GD-Gy)*K:/*|*/abs(SU-Sy)*K+abs(Gx-Sx)+abs(GD-SU)+abs(Gy-GD)*K,//予观夫巴陵盛状，在洞庭一湖，衔远山，吞长江，浩浩汤汤，横无际涯，朝晖夕阴，气象万千，此则岳阳楼之大官也，前人之述备矣。
	/*/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|*/abs(SU-Sy)*K+abs(GL-Sx)+abs(Gy-SU)+abs(Gx-GL)*K,//然则北通巫峡，南极潇湘，迁客骚人，多会于此，览物之情，得无异乎？
	/*\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|*/abs(SU-Sy)*K+abs(GR-Sx)+abs(Gy-SU)+abs(GR-Gx)*K,//六王毕，四海一，蜀山兀，阿房出。覆压三百余里，隔离天日。骊山北构而西折，直走咸阳。二川溶溶，流入宫墙。
    SL==GL?abs(SD-Sy)*K+((SD==GU)?abs(Gx-Sx):min({abs(SL-Sx)+abs(GL-Gx),abs(SR-Sx)+abs(GR-Gx)}))+abs(GU-SD)+abs(GU-Gy)*K:/*|*/abs(Sy-SD)*K+abs(Gx-Sx)+abs(GU-SD)+abs(GU-Gy)*K,//五步一楼，十步一阁；廊腰缦回，檐牙高啄；各抱地势，钩心斗角。盘盘焉，囷囷焉，矗不知其几千万落。长桥卧波，未云何龙？复道行空，不霁何虹？
    SL==GL?abs(SD-Sy)*K+((SD==GD)?abs(Sx-Gx):min({abs(SL-Sx)+abs(GL-Gx),abs(SR-Sx)+abs(GR-Gx)}))+abs(GD-SD)+abs(GD-Gy)*K:/*|*/abs(Sy-SD)*K+abs(Gx-Sx)+abs(GD-SD)+abs(Gy-GD)*K,//高低冥迷，不知西东。歌台暖响，春光融融；舞殿冷袖，风雨凄凄。一日之内，一宫之间，而气候不齐。
	/*/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|*/abs(Sy-SD)*K+abs(Gy-SD)+abs(GL-Sx)+abs(Gx-GL)*K,//
	/*\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|*/abs(Sy-SD)*K+abs(Gy-SD)+abs(GR-Sx)+abs(GR-Gx)*K,//
	/*/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|*/abs(Sx-SL)*K+abs(Gx-SL)+abs(GU-Sy)+abs(GU-Gy)*K,//
	/*\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|*/abs(Sx-SL)*K+abs(Gx-SL)+abs(GD-Sy)+abs(Gy-GD)*K,//
    SU==GU?abs(SL-Sx)*K+((SL==GL)?abs(Sy-Gy):min({abs(SU-Sy)+abs(GU-Gy),abs(SD-Sy)+abs(GD-Gy)}))+abs(GL-SL)+abs(GL-Gx)*K:/*|*/abs(Sx-SL)*K+abs(Gy-Sy)+abs(GL-SL)+abs(Gx-GL)*K,//
	SU==GU?abs(SL-Sx)*K+((SL==GR)?abs(Gy-Sy):min({abs(SU-Sy)+abs(GU-Gy),abs(SD-Sy)+abs(GD-Gy)}))+abs(GR-SL)+abs(GR-Gx)*K:/*|*/abs(Sx-SL)*K+abs(Gy-Sy)+abs(GR-SL)+abs(GR-Gx)*K,//
	/*/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|*/abs(SR-Sx)*K+abs(Gx-SR)+abs(GU-Sy)+abs(GU-Gy)*K,//
	/*\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|*/abs(SR-Sx)*K+abs(Gx-SR)+abs(GD-Sy)+abs(Gy-GD)*K,//
	SU==GU?abs(SR-Sx)*K+((SR==GL)?abs(Gy-Sy):min({abs(SU-Sy)+abs(GU-Gy),abs(SD-Sy)+abs(GD-Gy)}))+abs(GL-SR)+abs(GL-Gx)*K:/*|*/abs(SR-Sx)*K+abs(Gy-Sy)+abs(GL-SR)+abs(Gx-GL)*K,//
	SU==GU?abs(SR-Sx)*K+((SR==GR)?abs(Sy-Gy):min({abs(SU-Sy)+abs(GU-Gy),abs(SD-Sy)+abs(GD-Gy)}))+abs(GR-SR)+abs(GR-Gx)*K:/*|*/abs(SR-Sx)*K+abs(Gy-Sy)+abs(GR-SR)+abs(GR-Gx)*K,//
			
			});
		
		cout<<ans<<'\n';
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc258_f [ABC258F] Main Street

- 作者：chenzefan（UID 1046121）
- 发布时间：2025-12-02 22:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3aq37mgh

[题目传送门](https://www.luogu.com.cn/problem/AT_abc258_f)
## 思路
~~怎么题解都差不多？~~

我们看了题目后显然有了思路，那么为什么这题是蓝？显然是因为细节原因。下面思路里会进行代码封装，简洁明了。

思路显然是分类 $17$ 次，即起点上下左右，终点上下左右共 $4 \times 4 =16$ 加上最开始直接走的 $1$ 种，共 $17$ 种。

下文简称上为 $\text{u}$，下为 $\text{d}$，左为 $\text{l}$，右为 $\text{r}$。

那么我们只需要把起点和终点的上下左右最近的大通道找出来即可。

显然有：
```cpp
int su=sy/B*B,eu=ey/B*B;//up
int sd=su+B,ed=eu+B;//down
int sl=sx/B*B,el=ex/B*B;//left
int sr=sl+B,er=el+B;//right
```
s 前缀表示起点，e 前缀表示终点。

那么直接暴力枚举 $16$ 种情况就行。
```cpp
//up
ans=min(ans,dis(sx,su,ex,eu)+abs(sy-su)*K+abs(ey-eu)*K);
ans=min(ans,dis(sx,su,ex,ed)+abs(sy-su)*K+abs(ey-ed)*K);
ans=min(ans,dis(sx,su,el,ey)+abs(sy-su)*K+abs(ex-el)*K);
ans=min(ans,dis(sx,su,er,ey)+abs(sy-su)*K+abs(ex-er)*K);
//down
ans=min(ans,dis(sx,sd,ex,eu)+abs(sy-sd)*K+abs(ey-eu)*K);
ans=min(ans,dis(sx,sd,ex,ed)+abs(sy-sd)*K+abs(ey-ed)*K);
ans=min(ans,dis(sx,sd,el,ey)+abs(sy-sd)*K+abs(ex-el)*K);
ans=min(ans,dis(sx,sd,er,ey)+abs(sy-sd)*K+abs(ex-er)*K);
//left
ans=min(ans,dis(sl,sy,ex,eu)+abs(sx-sl)*K+abs(ey-eu)*K);
ans=min(ans,dis(sl,sy,ex,ed)+abs(sx-sl)*K+abs(ey-ed)*K);
ans=min(ans,dis(sl,sy,el,ey)+abs(sx-sl)*K+abs(ex-el)*K);
ans=min(ans,dis(sl,sy,er,ey)+abs(sx-sl)*K+abs(ex-er)*K);
//right
ans=min(ans,dis(sr,sy,ex,eu)+abs(sx-sr)*K+abs(ey-eu)*K);
ans=min(ans,dis(sr,sy,ex,ed)+abs(sx-sr)*K+abs(ey-ed)*K);
ans=min(ans,dis(sr,sy,el,ey)+abs(sx-sr)*K+abs(ex-el)*K);
ans=min(ans,dis(sr,sy,er,ey)+abs(sx-sr)*K+abs(ex-er)*K);
```
我们则可以定义 $dis(x1,y1,x2,y2)$ 表示从 $(x1,y1)$ 到 $(x2,y2)$ 的最短距离。具体来讲，可以分为同行、同列、不同行也不同列的 $3$ 种情况。
```cpp
int dis(int x1,int y1,int x2,int y2){
    if(x1%B==0&&x2%B==0&&y1/B==y2/B){
    	int len1=abs(x1-x2)+min(y1%B+y2%B,B*2-y1%B-y2%B);
    	int len2=abs(y1-y2)+abs(x1-x2)*K;
    	return min(len1,len2);
    }
    if(y1%B==0&&y2%B==0&&x1/B==x2/B){
    	int len1=abs(y1-y2)+min(x1%B+x2%B,B*2-x1%B-x2%B);
    	int len2=abs(x1-x2)+abs(y1-y2)*K;
    	return min(len1,len2);
    }
    return abs(x2-x1)+abs(y2-y1);
}
```
注意如上判断中，$len1$ 和 $len2$ 表示 $2$ 种不同路径。于是我们有了代码。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int t,B,K,sx,sy,ex,ey,ans;
int dis(int x1,int y1,int x2,int y2){
    if(x1%B==0&&x2%B==0&&y1/B==y2/B){
    	int len1=abs(x1-x2)+min(y1%B+y2%B,B*2-y1%B-y2%B);
    	int len2=abs(y1-y2)+abs(x1-x2)*K;
    	return min(len1,len2);
    }
    if(y1%B==0&&y2%B==0&&x1/B==x2/B){
    	int len1=abs(y1-y2)+min(x1%B+x2%B,B*2-x1%B-x2%B);
    	int len2=abs(x1-x2)+abs(y1-y2)*K;
    	return min(len1,len2);
    }
    return abs(x2-x1)+abs(y2-y1);
}
signed main(){
	scanf("%lld",&t);
	while(t--){
		scanf("%lld%lld%lld%lld%lld%lld",&B,&K,&sx,&sy,&ex,&ey);
		ans=(abs(sx-ex)+abs(sy-ey))*K;
		int su=sy/B*B,eu=ey/B*B;//up
	    int sd=su+B,ed=eu+B;//down
	    int sl=sx/B*B,el=ex/B*B;//left
	    int sr=sl+B,er=el+B;//right
	    //up
		ans=min(ans,dis(sx,su,ex,eu)+abs(sy-su)*K+abs(ey-eu)*K);
		ans=min(ans,dis(sx,su,ex,ed)+abs(sy-su)*K+abs(ey-ed)*K);
		ans=min(ans,dis(sx,su,el,ey)+abs(sy-su)*K+abs(ex-el)*K);
		ans=min(ans,dis(sx,su,er,ey)+abs(sy-su)*K+abs(ex-er)*K);
		//down
		ans=min(ans,dis(sx,sd,ex,eu)+abs(sy-sd)*K+abs(ey-eu)*K);
		ans=min(ans,dis(sx,sd,ex,ed)+abs(sy-sd)*K+abs(ey-ed)*K);
		ans=min(ans,dis(sx,sd,el,ey)+abs(sy-sd)*K+abs(ex-el)*K);
		ans=min(ans,dis(sx,sd,er,ey)+abs(sy-sd)*K+abs(ex-er)*K);
		//left
		ans=min(ans,dis(sl,sy,ex,eu)+abs(sx-sl)*K+abs(ey-eu)*K);
		ans=min(ans,dis(sl,sy,ex,ed)+abs(sx-sl)*K+abs(ey-ed)*K);
		ans=min(ans,dis(sl,sy,el,ey)+abs(sx-sl)*K+abs(ex-el)*K);
		ans=min(ans,dis(sl,sy,er,ey)+abs(sx-sl)*K+abs(ex-er)*K);
		//right
		ans=min(ans,dis(sr,sy,ex,eu)+abs(sx-sr)*K+abs(ey-eu)*K);
		ans=min(ans,dis(sr,sy,ex,ed)+abs(sx-sr)*K+abs(ey-ed)*K);
		ans=min(ans,dis(sr,sy,el,ey)+abs(sx-sr)*K+abs(ex-el)*K);
		ans=min(ans,dis(sr,sy,er,ey)+abs(sx-sr)*K+abs(ex-er)*K);
		printf("%lld\n",ans);
	}
	return 0;
}
```
撒花！

---

### 题解 8：ABC258F 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-06-11 18:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8cn9w6bf

发现这题有个远古的 WA 就来改了（

发现走法很多种，不想分类讨论，考虑最短路。

设起点编号为 $1$，终点为 $11$。

$x = Bn$ 和 $y = Bn$ 把坐标系分成了若干块。考虑过起点作一条平行于 $Ox$ 的直线，与左右两条 $x = Bn$ 的线有两个交点，给它们编号 $3, 5$，同样地作一条平行于 $Oy$ 的直线，与上下两条 $y = Bn$ 的线有两个交点，给它们编号 $4, 2$。然后把起点所在块的四个角分别编号 $6, 7, 8, 9$，然后连 $1 \to 2, 3, 4, 5$，$2, 3, 4, 5$ 再连到 $6, 7, 8, 9$，像这样：

![](https://s1.ax1x.com/2023/06/11/pCZCs4P.png)

对于终点也是类似地建图，编号相对于起点 $+ 10$。

那对于起点和终点不在一个块的情况，先走到起点所在块的四个角的一个再走到终点所在块四个角的一个是一种备选方案。因此连边 $x \to y + 10, x, y \in \{6, 7, 8, 9\}$，边权可以算出来。

在同一个块内，或者起点终点两个块相邻，可以不走到四个角，这个要特判，连相应的边。这里因为连边较复杂不展开，可以看代码。

然后跑一遍 $1$ 到 $11$ 的最短路就行。

[code](https://atcoder.jp/contests/abc258/submissions/42197793)

---

