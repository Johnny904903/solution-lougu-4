# CF89D Space mines

- 难度：提高+/省选−（difficulty=5）
- 标签：二分, 三分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF89D

## 题目描述

很久很久以前，在遥远的银河系……

达斯•韦达发现了反叛军基地的位置。现在，他准备用死星摧毁这个基地（以及基地所在的整颗星球）。

反叛军获知死星即将来袭后，决定使用他们的新型秘密武器——太空地雷。我们来描述一下太空地雷的结构。

每颗太空地雷的本体呈球形（我们称之为雷体），半径为 $r$ ，球心为 $O$。有若干个尖刺从球心伸出。每个尖刺都可以表示为一条线段，连接雷体的中心与某一点 $P$，满足 $|OP| > r$（运输过长尖刺的雷会很困难），其中 $|OP|$ 表示连接 $O$ 和 $P$ 的线段长度。描述 $P$ 点时，方便起见，使用向量 $p$ 满足 $P = O + p$。

死星呈球形，半径为 $R$（$R$ 大于任何一个雷体的半径）。它以速度 $|v|$ 沿 $v$ 向量的方向匀速移动。在反叛军发现死星那一刻，死星位于点 $A$。

反叛军在死星的路线上布置了 $n$ 颗太空地雷。我们可以把这些地雷视作静止的。死星不知道地雷的存在，也无法发现它们，因此不会改变运动方向。一旦死星碰到地雷（无论是雷体还是某根尖刺），地雷就会爆炸并摧毁死星。这里的“碰到”指空间中存在一个点同时属于地雷与死星。若死星可以无限长时间移动而不接触任何地雷，则不会被摧毁。

请帮反叛军判断能否利用太空地雷摧毁死星。如果能够，输出死星从被发现到被摧毁的时间。

## 输入格式

输入的第一行包含 $7$ 个整数 $A_{x},A_{y},A_{z},v_{x},v_{y},v_{z},R$，分别表示死星的初始位置、运动方向和半径（$-10 \leq v_{x},v_{y},v_{z} \leq 10$，$|v| > 0$，$0 < R \leq 100$）。

第二行包含一个整数 $n$，表示地雷数量（$1 \leq n \leq 100$）。接下来是 $n$ 个数据块，第 $i$ 个数据块描述第 $i$ 颗地雷。

每个数据块的第一行包含 $5$ 个整数 $O_{ix},O_{iy},O_{iz},r_{i},m_{i}$，分别表示第 $i$ 颗地雷的中心坐标、雷体半径和尖刺数量（$0 < r_{i} < 100, 0 \leq m_{i} \leq 10$）。之后接下来的 $m_{i}$ 行，每行描述该地雷的一根尖刺，包含 $3$ 个整数 $p_{ijx},p_{ijy},p_{ijz}$，表示这根尖刺指向的向量坐标（满足 $|p_{ij}| > r_i$）。

地雷中心和死星中心的坐标为整数，绝对值不超过 $10000$。保证对于任意 $1 \leq i \leq n$ 均有 $R > r_i$。对于任意两颗雷（$i \neq j$），有 $|O_i O_j| > r_i + r_j$。初始状态下，死星与所有地雷互不相交。

## 输出格式

如果反叛军能够利用太空地雷摧毁死星，输出从死星被发现到被摧毁的时间。

如果死星不会接触任何地雷，输出“-1”。

对于输出的答案，允许 $10^{-6}$ 的绝对或相对误差。

## 样例

### 样例输入 #1

```text
0 0 0 1 0 0 5
2
10 8 0 2 2
0 -3 0
2 2 0
20 0 0 4 3
2 4 0
-4 3 0
1 -5 0
```

### 样例输出 #1

```text
10.0000000000
```

### 样例输入 #2

```text
8 8 4 4 4 2 6
1
-2 -2 -1 3 0
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
30 30 2 1 2 1 20
3
0 0 40 5 1
1 4 4
-10 -40 -5 7 0
100 200 95 8 1
-10 0 0
```

### 样例输出 #3

```text
74.6757620881
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：CF89D Space mines

- 作者：yingkeqian9217（UID 310639）
- 发布时间：2026-12-25 14:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dy2irnr9

看到没有题解就写了一篇/qq。

::::info[如果你不会计算几何]
[oi-wiki](https://oi-wiki.org/geometry/)。
::::

注意到不同地雷是独立的，我们可以对每个地雷求出最短相遇时间然后取最小值。接下来只考虑单个地雷的情况。

先考虑没有尖刺的情况，也就是要找到用时最短的 $A$ 使得 $|A-O|\le r+R$。即 $A$ 沿一条射线 $A_0A_1$ 移动第一次与球心为 $O$，半径为 $r'=r+R$ 的球相遇的时间，其中 $A_0$ 为 $A$ 的初始点，$A_1=A_0+v$。

由于球具有良好的对称性，我们一个包含点 $O,A,A_0$ 所在的平面，那么球在这个面上的投影为一个圆，射线 $AA_0$ 不变，我们就将问题转换为了二维情形。

::::info[如果你不会求点与直线所在的平面]
三维叉积：众所周知，二维平面上两个向量的叉积就是它们之间的有向面积，即 $a_xb_y-b_xa_y$，我们类似定义三维叉积为 $a\times b=(a_yb_z-b_ya_z,a_zb_x-a_xb_z,a_xb_y-b_xa_y)$，也就是将二维叉积轮换了一次。对称性显然。

可以证明，$c=a\times b \perp a$ 且 $c\perp b$，且 $|c|$ 就是 $a,b$ 之间的有向面积。于是 $c$ 垂直于 $a,b$ 所在平面，是该平面的法向量。

对于点 $X$ 与 $AB$，任取该平面上两向量求叉积即可。如求 $(A-X)\times (B-X)$ 即可获得经过 $X$ 的法向量。
::::

既然是二维的圆与射线交点，方法就很多了，但是注意判相离的情况。否则你甚至可以将这两个交点算出来，且覆盖的就是一个直线上的区间。当然事实上由于区间的性质，我们只需考虑初始点，以及两个边界上相交的情形即可。

::::info[如果你不会求二维圆与直线的交点]
~如果你完全不想思考，你可以直接解一元二次方程。~

初中知识告诉我们，根据 $O$ 至直线 $AB$ 的距离可以判断交点个数。

过 $O$ 向 $AB$ 做垂线，设垂足为 $H$。注意到根据点积定义 $\frac{(O-A)\cdot(B-A)}{|AB|}=|AH|$，结合 $H=A+\frac{AH}{|AB|}(B-A)$，可得 $H$ 坐标。

于是得到 $O$ 到 $AB$ 距离 $h=|OH|$。若交点存在，设左右交点为 $X_1,X_2$，有 $|HX_1|=|HX_2|=\sqrt{r^2-|OH|^2}$。结合 $X=H\pm \frac{\sqrt{r^2-|OH|^2}}{|AH|}(A-H)$，可解。

整理出来完整式子还是很简洁的，我认为比解方程代来代去优美一些。
::::

接下来考虑尖刺，也就是与线段 $OP$ 相交的情形。首先判掉移动球与 $P$ 相交的情况，可以认为 $P$ 是一个半径为 $0$ 的球，于是转化为第一种情况。

然后我们看起来就要处理球与线段的相交了，这看起来至少要写一个求异面直线的平行平面一样的东西，~我真的写了~。但是其实不需要，注意到题目保证 $R>r$，且 $r< |OP|\le \frac32r$，这使我们不需要考虑先碰到线段中间的情况。

感性理解一下就是移动球太大了，不可能碰到尖刺顶之前碰到里面。或许把问题对称一下更好理解，考虑所有会碰到地雷的圆心位置，于是可以认为移动的是射线，尖刺覆盖范围是若干顶端为半球的圆柱，地雷主体是一个半径为 $R+r$ 的大球，而这个大球覆盖了圆柱除了顶端为半球的部分，于是圆柱部分就不会露出来了。

代数证明也是简单的，注意到若仅碰到尖刺中部，与大球球心的距离不多于 $\sqrt{r_0^2+R^2}\le r+R$，被中心球覆盖，于是无需考虑。

```cpp
#include<bits/stdc++.h>
typedef long double ld;
using namespace std;

//3D vector
struct vec{
	ld x,y,z;
	vec():x(0),y(0),z(0){}
	vec(ld _x,ld _y,ld _z):x(_x),y(_y),z(_z){}
	vec operator +(vec v){return vec(x+v.x,y+v.y,z+v.z);}
	vec operator -(vec v){return vec(x-v.x,y-v.y,z-v.z);}
	vec operator ^(vec v){return vec(y*v.z-v.y*z,z*v.x-v.z*x,x*v.y-v.x*y);}//cross product
	ld operator *(vec v){return (x*v.x+y*v.y+z*v.z);}//dot product
	vec operator *(ld k){return vec(x*k,y*k,z*k);}
	friend istream& operator >>(istream& in,vec& v){in>>v.x>>v.y>>v.z;return in;}
	friend ostream& operator <<(ostream& out,vec v){out<<'('<<v.x<<','<<v.y<<','<<v.z<<')';return out;}
}A,v,O,P;
ld norm(vec v){return sqrtl((v)*(v));}//length
vec operator *(ld k,vec v){return v*k;}
ld R,ans=1e18,r;
int n,m;
void check(vec x){
	if((x-A)*v<0) return;
	ans=std::min(ans,(x-A)*v/(v*v));//update the answer
}
vec nodeseg(vec o,vec x,vec y){
	return x+(y-x)*(((o-x)*(y-x))/((y-x)*(y-x)));//find the foot of the perpendicular
}
void work(vec O,ld r){
	if(norm(A-O)<=r) return ans=0,void();
	vec o=nodeseg(O,A,A+v);
	vec f=(A-O)^(A+v-O);
	ld d=r*r-(f*f)/(v*v);
	if(d<0) return;
	d=sqrtl(d);
	check(o-v*(d/norm(v))),check(o+v*(d/norm(v)));
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0);
	cin>>A>>v>>R>>n;
	while(n--){
		cin>>O>>r>>m;
		work(O,r+R);//mine body
		while(m--){
			cin>>P;
			P=O+P;
			work(P,R);//spike endpoint
		}
	}
	if(ans>=1e18) ans=-1;//no solution
	cout<<fixed<<setprecision(10)<<ans<<'\n';
	return 0;
}
```

---

