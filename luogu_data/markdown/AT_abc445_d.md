# AT_abc445_d [ABC445D] Reconstruct Chocolate

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, STL
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc445_d

## 题目描述

桌子上放着 $N$ 块巧克力，每块编号为 $i\ (1 \leq i \leq N)$，第 $i$ 块为高 $h_i$、宽 $w_i$ 的矩形。

已知这些巧克力块是通过如下操作获得的：

- 开始时，手上有一块高 $H$、宽 $W$ 的完整巧克力，桌子上还没有放置任何巧克力块。
- 反复进行如下操作 $N-1$ 次：
    - 将手上的一块巧克力在块的边界处分成两个部分，分割后得到的两块依然是矩形。
    - 把其中一块放在桌子上，手上保留另一块。
- 最后一步，将手上剩下的那块巧克力也放在桌子上。

请你找出一种方式，将这 $N$ 块巧克力拼成高 $H$、宽 $W$ 的矩形，满足以下条件：

- 不同的块之间不能重叠。
- 不允许旋转巧克力，即对于 $h \neq w$，高 $h$、宽 $w$ 的巧克力不能以高 $w$、宽 $h$ 的形式放置。

## 输入格式

输入通过标准输入给出，格式如下：

> $H\ W\ N\ h_1\ w_1\ h_2\ w_2\ \ldots\ h_N\ w_N$

## 输出格式

对于每一块巧克力 $i\ (1 \leq i \leq N)$，设其左上角放置在整个大矩形的第 $x_i$ 行、第 $y_i$ 列（从左上角起，分别从上到下、从左到右计数）。请输出如下格式：

> $x_1\ y_1\ x_2\ y_2\ \ldots\ x_N\ y_N$

如果存在多种合法的方案，输出任意一种即可。

## 样例

### 样例输入 #1

```text
4 6 6
2 2
1 4
3 1
1 2
3 1
4 2
```

### 样例输出 #1

```text
2 2
4 1
1 1
1 2
1 4
1 5
```

### 样例输入 #2

```text
100 100 20
72 7
4 74
17 67
20 67
96 3
1 95
5 81
87 3
3 87
16 67
95 8
100 2
92 1
3 98
92 5
87 3
1 98
19 67
11 74
87 1
```

### 样例输出 #2

```text
7 89
90 22
62 22
7 22
4 96
99 1
94 15
7 19
4 9
27 22
4 1
1 99
7 14
1 1
7 9
7 16
100 1
43 22
79 22
7 15
```

## 提示

### 样例解释 1

样例输出展示的拼法如下图所示：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc445_d/48a82eb918e950f964763b141003c6558a3a6a74883fbb33f0c236ca3a9ac670.png)

### 数据范围

- $1 \leq H \leq 10^9$
- $1 \leq W \leq 10^9$
- $2 \leq N \leq 2\times 10^5$
- $1 \leq h_i \leq H$
- $1 \leq w_i \leq W$
- 保证输入数据是按照题目描述中的方式分割得到的。
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：chinazhanghaoxun（UID 684848）
- 发布时间：2026-02-16 10:22
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/v1u2ujpi

# ABC445D Reconstruct Chocolate - Solution

## 题意

已知 $N$ 个小矩形，大小 $h_i\times w_i$，它们是通过反复切割一个 $H\times W$ 的大矩形得到的。现在要还原这个过程，找出一种不重叠、不旋转的拼法，把所有小矩形拼回原来的大矩形，输出每个小矩形的左上角坐标。

## 分析

模拟将小矩形还原的过程不好实现，于是可以考虑逆向构造，寻找将大矩形拆分成 $N$ 个满足条件的小矩形的方法。因为这些小矩形都是由某个大矩形分割出来的，因此设某个大矩形 $H_0\times W_0$，则两个小矩形一定满足 $h_i=h_j=H_0$ 或 $w_i=w_j=W_0$。

## 思路

基于上述观察，我们可以考虑贪心，每次维护当前剩余位置的长 $nowH$ 和宽 $nowW$，从剩下未选择的小矩形中，选 $h_i=nowH$ 或 $w_i=nowW$ 的矩形放在区域的左上角，接下来更新剩余区域：

- 如果放的是 $h$ 匹配的矩形，占据整行，剩余区域宽度减少，即 $nowW\gets nowW-w_i$
- 如果放的是 $w$ 匹配的矩形，占据整列，剩余区域长度减少，即 $nowH\gets nowH-h_i$

## 实现

因为输入保证是由切割过程得到的，所以逆向过程中，每次必然存在一个未放置的矩形，要么高度等于剩余高度，要么宽度等于剩余宽度。因为这样的矩形一定是剩下区域的 $nowH$ 或 $nowW$，因此其 $nowH$ 或 $nowW$ 一定是最大的。我们按高度降序和宽度降序分别排序，总能找到这样的矩形。

## 代码

- $ordH$ 表示按长度排序矩形的顺序，$ordW$ 表示按宽度排序矩形的顺序
- $idxH$ 表示按长度排序取到的位置，$idxW$ 表示按宽度排序取到的位置
- $nowH$ 表示剩余区域的长度，$nowW$ 表示剩余区域的宽度
- $curX$ 表示当前矩形左上角的行坐标，$curY$ 表示当前矩形左上角的列坐标
- $used$ 记录当前矩形是否已经被取出

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxN=2e5+5;
int H,W,N,h[maxN],w[maxN],ordH[maxN],ordW[maxN],ansX[maxN],ansY[maxN];
bool used[maxN];

bool cmp1(int x,int y){
	return h[x]>h[y];
}
bool cmp2(int x,int y){
	return w[x]>w[y];
}

int main(){
	cin>>H>>W>>N;
	for(int i=1;i<=N;i++){
		cin>>h[i]>>w[i];
		ordH[i]=ordW[i]=i;
	}
	//按长度和宽度分别排序 
	sort(ordH+1,ordH+N+1,cmp1);
	sort(ordW+1,ordW+N+1,cmp2);
	
	int idxH=1,idxW=1,nowH=H,nowW=W,curX=1,curY=1;
	for(int i=1;i<=N;i++){
		while(used[ordH[idxH]]) idxH++;
		while(used[ordW[idxW]]) idxW++;
		if(h[ordH[idxH]]==nowH){ //长度满足 
			int piece=ordH[idxH];
			used[piece]=1;
			ansX[piece]=curX;
			ansY[piece]=curY;
			nowW-=w[piece]; //更新剩余区域
			curY+=w[piece];
		}else{ //宽度满足
			int piece=ordW[idxW];
			used[piece]=1;
			ansX[piece]=curX;
			ansY[piece]=curY;
			nowH-=h[piece]; //更新剩余区域
			curX+=h[piece];
		}
	}
	
	for(int i=1;i<=N;i++)
		cout<<ansX[i]<<" "<<ansY[i]<<endl;
	return 0;
}
```

---

### 题解 2：AT_abc445_d 题解

- 作者：fft_type（UID 1399239）
- 发布时间：2026-02-14 21:31
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/es8zepoe

**注意**：题目中 $x,y$ 的定义与常见定义是相反的。本题中，$x$ 代表行数，$y$ 代表列数。

根据题面，两块巧克力可以由同一块巧克力分割而成，当且仅当两块巧克力的**长或宽相等**。

由于题目一定有解，我们就大胆模拟碎片重新拼合的过程：

1. 首先存储**剩余部分**（待拼合部分）的宽 $w$、高 $h$、左上角坐标 $(y,x)$。初始时，$w=W$，$h=H$，$x=y=1$；
2. 如果存在一个未使用的巧克力碎片**宽恰好为 $W$**，就将其填入在 $(y,x)$ 处；
3. 如果不存在，那么由于题目有解，一定存在一个未使用的碎片**高恰好为 $H$**。将其填入在 $(y,x)$ 处；
4. 根据填入的碎片，更新剩余部分的宽、高、坐标；
5. 如果 $w=0$ 或 $h=0$，那么拼合完成，输出每个碎片的坐标；否则还需继续拼合，回到第 $2$ 步。

:::success[AC Code]
```cpp
#include<bits/stdc++.h> 
using namespace std;
int N;
int W[314159], H[314159], WW, HH, X=1, Y=1;
map<int, vector<int> > fndw;
map<int, vector<int> > fndh;
map<int, int> szw, szh;
int used[314159];
int find_w_pop(int w){
	if(szw[w]){
		int ans = fndw[w][--szw[w]];
		while(ans && used[ans]){
			fndw[w].pop_back();
			if(szw[w])
				ans = fndw[w][--szw[w]];
			else
				ans = 0;
		}
		used[ans] = 1;
		return ans;
	}
	return 0;
}
int find_h_pop(int h){
	if(szh[h]){
		int ans = fndh[h][--szh[h]];
		while(ans && used[ans]){
			fndh[h].pop_back();
			if(szh[h])
				ans = fndh[h][--szh[h]];
			else
				ans = 0;
		}
		used[ans] = 1;
		return ans;
	}
	return 0;
}
void find_w_add(int w, int id){
	if(szw[w]){
		fndw[w].push_back(id);
	}else{
		vector<int> a;
		a.push_back(id);
		fndw[w] = a;
	}
	szw[w]++;
}
void find_h_add(int h, int id){
	if(szh[h]){
		fndh[h].push_back(id);
	}else{
		vector<int> a;
		a.push_back(id);
		fndh[h] = a;
	}
	szh[h]++;
}



int aX[314159], aY[314159];
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	
	cin>>HH>>WW>>N;
	for(int i = 1; i <= N; i++){
		cin>>H[i]>>W[i];
		//cout<<"k-"<<H[i]<<" "<<W[i]<<endl;
		find_w_add(W[i], i);
		find_h_add(H[i], i);
	}
	
	while(WW && HH){
		//cout<<"i-"<<HH<<" "<<WW<<endl;
		int i;
		if(i = find_w_pop(WW)){
			//cout<<"Choose "<<i<<" szw["<<W[i]<<"]="<<szw[W[i]]<<endl;
			aX[i] = X, aY[i] = Y;
			Y += H[i];
			HH -= H[i];
		}else{
			i = find_h_pop(HH);
			//cout<<"Choose "<<i<<" szh["<<H[i]<<"]="<<szh[H[i]]<<endl;
			aX[i] = X, aY[i] = Y;
			X += W[i];
			WW -= W[i];
		}
	}
	
	for(int i = 1; i <= N; i++){
		cout<<aY[i]<<" "<<aX[i]<<endl;
	}
}
```
:::

---

### 题解 3：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：Pure_ManaWing（UID 1073476）
- 发布时间：2026-02-16 17:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s9pxc8ne

# 题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

既然题目中 $H,W$ 都是已知的，而且摆放方式还是不唯一的，那每次都反复取出高度最大的块和宽度最大的块，然后检查能不能填进目前的空区域。

时间复杂度方面只有排序和取出两步，显然不会超时。注意要把按高度降序排列的数组和按宽度降序排列的数组分开来。

题外话：洛谷什么时候暗改会自动修改代码里运算符了？

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+2;
int h,w,n,i = 1,j = 1;
struct node{
	int x,y,d;
};
node a[N],b[N],c[N];
int ax[N],ay[N],p[N];
bool cm1(node aa,node bb){return aa.x>bb.x;}
bool cm2(node aa,node bb){return aa.y>bb.y;}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>h>>w>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i].x>>a[i].y;
		a[i].d = i;
		c[i] = b[i] = a[i];
	}
	sort(b+1,b+n+1,cm1);
	sort(c+1,c+n+1,cm2);
	for(int kkk=1;kkk<=n;kkk++){
		while(p[b[i].d]&&i<=n)i++;
		while(p[c[j].d]&&i<=n)j++;
		if(b[i].x==h){
			ax[b[i].d] = h-b[i].x+1;
			ay[b[i].d] = w-b[i].y+1;
			w-=b[i].y;
			p[b[i].d] = 1;
			i++;
		}else{
			ax[c[j].d] = h-c[j].x+1;
			ay[c[j].d] = w-c[j].y+1;
			h-=c[j].x;
			p[c[j].d] = 1;			
			j++;
		}
	}
	for(int i=1;i<=n;i++)cout<<ax[i]<<" "<<ay[i]<<"\n";
	return 0;
}

```

---

### 题解 4：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：Leo_29（UID 1265459）
- 发布时间：2026-02-16 16:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qrlm9vdj

# Reconstruct Chocolate
## 题意
你有一些巧克力块，第 $i$ 块高 $h_i$，宽 $w_i$。

这些巧克力块是一大块高 $H$ 宽 $W$ 的大巧克力经过这样 $N - 1$ 次操作得到的：
- 把桌上的巧克力块按照一条边线分为两个矩形。
- 拿走一块巧克力，把另一块留在桌上。

现在，我们要找一种方案，把这 $N$ 块巧克力重新拼成一大块巧克力。要求不能旋转小巧克力块。

对于每个巧克力块，输出其左上角的坐标。输出任意一种方案即可。
## 思路
这题确实挺烦的，但是我似乎有一个不同于大家的解法。

我想的是：既然是用这样的方式分裂的巧克力块，我们可不可以按照同样的方式拼出最初的巧克力块？
主要的思路就是，每次取出当前原来被你放进手中的巧克力块并记录答案，再找下一个被你放进手中的巧克力块，直到找完为止。

有了以上的思路，下面就是我的解法。

我们用**两个优先队列**分别记录巧克力块，其中一个**按照高降序排序**，另外一个**按照宽降序排序**。

然后，我们引入两个变量 $nowx$ 与 $nowy$，记录**现在巧克力块的大小**。初始 $nowx = H$，$nowy = W$。

我们每次找一个 $h_i = nowx$ 或者 $w_i = nowy$ 的巧克力块，因为这样说明这块巧克力是当前被放进手中的那块（因为另外一块肯定变得更小了），把它标记为已使用，并出队。并且记录它的答案。

这里的我引入了两个变量 $x$ 与 $y$ 记录当前左上角的坐标（记录答案）。

每次记录完当前答案之后，我们更改 $x$ 与 $y$ 的值即可，下次继续记录答案。
举例子，如果这次的巧克力块使宽度变化，我们就将 $x$ 减去变化量；如果使高度变化，就将 $y$ 减去变化量。

注意要随时把已经用过的巧克力块出队。

最后再将记录好的答案输出就行了。
## 代码部分
```cpp
#include <bits/stdc++.h>
using namespace std;
int h, w, maxh = 0, maxw = 0, now, nowx, nowy;
pair<int, int> ans[200010];
int n;
int a[200010], b[200010];
bool used[200010];
struct node
{
	int a, b;
}c[200010];
int main()
{
	cin >> h >> w >> n;
	nowx = h, nowy = w;
	priority_queue<pair<int, int> > q1, q2;
	//q1 记录 h
	//q2 记录 w 
	for(int i = 1;i <= n;i ++)
	{
		cin >> c[i].a >> c[i].b;
		q1.push({c[i].a, i});//分别入队 
		q2.push({c[i].b, i});
	}
	int x = 1, y = 1;
	while(!q1.empty() && !q2.empty())
	{
		while(!q1.empty() && used[q1.top().second])//先分别出队 
			q1.pop();
		while(!q2.empty() && used[q2.top().second])
			q2.pop();
		if(!q1.empty() && q1.top().first == nowx)
		{
			int p = q1.top().second;
			used[p] = 1;
			ans[p] = {x, y};
			q1.pop();
			int a = c[p].a, b = c[p].b;
			y += b;
			if(y >= w)
				y = 1;
			nowy -= b;
			continue;
		}
		if(!q2.empty() && q2.top().first == nowy)
		{
			int p = q2.top().second;
			ans[p] = {x, y};
			used[p] = 1;
			q2.pop();
			int a = c[p].a, b = c[p].b;
			x += a;
			if(x >= h)
				x = 1;
			nowx -= a;
			continue;
		}
	}
	
	for(int i = 1;i <= n;i ++)
		cout << ans[i].first << " " << ans[i].second << endl;
	return 0;
} 
```

---

### 题解 5：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-02-16 14:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ulckm8zs

# 题意
有一个 $h\times w$ 巧克力，按以下流程把它拆 $n-1$ 次拆成 $n$ 块巧克力：
1. 横或纵切一刀。
2. 选一块继续切，另一块不再切。
3. 巧克力不可旋转。

现在给出切后的 $n$ 块巧克力的长宽，构造一种把它们拼成原来的巧克力的方案：对于每块巧克力，输出其左上角的坐标。
# 做法
假设纵切，则由于有一块不再切，这块的长一定是 $h$，且显然长最大。

于是找到长度最大的巧克力，若它长度为 $h$，把它放在最右边，并从待选的巧克力中删除它。若它的宽度为 $k$，此时变成了一个拼 $h\times (w-k)$ 的巧克力的子问题。

横切同理。只不过是找到宽度最大的，看它的宽度是否为 $w$。

用两个 `set` 分别维护所有巧克力的长和宽，以及编号。由于 `set` 自动排序，可以快速取出长度或宽度最大的巧克力。删除一个巧克力时，从两个 `set` 中删除其记录。

时间复杂度 $O(n\log n)$，可过。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define pr pair<int,int>
#define fi first
#define se second
#define endl '\n'
using namespace std;
const int N=200005;
int n,h,w,x[N],y[N],rx[N],ry[N];
set<pr>stx,sty; // 两个 set 记录 (长，编号) 对和 (宽，编号) 对
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>h>>w>>n;
	for(int i=1;i<=n;i++)cin>>x[i]>>y[i],stx.emplace(x[i],i),sty.emplace(y[i],i);
	for(int i=1;i<=n;i++){
		auto itx=prev(stx.end()),ity=prev(sty.end()); // 找到最长和最宽的
		if(itx->fi==h){ // 纵切
			int id=itx->se; // 获取编号
			rx[id]=1;
			ry[id]=w-y[id]+1; // 置于最右边
			w-=y[id]; // 减少宽度
			stx.erase(itx); // 删除这块巧克力
			sty.erase(pr(y[id],id));
		}else{ // 横切，同理
			int id=ity->se;
			ry[id]=1;
			rx[id]=h-x[id]+1;
			h-=x[id];
			stx.erase(pr(x[id],id));
			sty.erase(ity);
		}
	}
	for(int i=1;i<=n;i++)cout<<rx[i]<<' '<<ry[i]<<'\n'; // 输出每块巧克力左上角坐标
	return 0;
}
```
:::

---

### 题解 6：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：Pyrf_uqcat（UID 1137860）
- 发布时间：2026-02-16 13:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/23a47thl

仔细审题。

题目中隐藏了个关键性质：这些小矩阵都是有最开始的大矩阵一次次切割而成，每次切割就会获得一块。

说明**这些小矩阵并不是毫无规律的矩阵**。

我们可以先将小矩阵分别按长和宽从大到小排序，接下来比较大矩阵当前的长和宽是否与小矩阵相等。因为是切割而成，所以必然有长或宽与大矩阵相等的小矩阵。直接将小矩阵拼在边界，并更新大矩阵的长和宽，继续往后比较即可。

时间复杂度在于排序 $O(n \log n)$。

---

### 题解 7：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：CommandSR（UID 844860）
- 发布时间：2026-02-16 10:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fzgqzwgo

## Solution

从题目给的这个生成规则入手，每次割一半就必有长度或高度和原来一样。

所以我们求出剩下的长度 $w'$ 和剩下的高度 $h'$，发现剩下的块中有 $h_i=h'$ 或 $w_i=w'$ 的就直接匹配。

直接做或许是 $O(n^2)$ 的，但是我们发现长度或高度匹配时是递减的，所以可以对长度或高度排序，然后用两个指针维护。

我赛时的方法是直接开两个优先队列分别记长和宽，每次取大的，如果当前长度或高度不足就不取，否则如果正好匹配就 `pop`。

需要记一下每个块有没有用过，否则可能会在匹配长或宽时都用到一遍这个块。

时间复杂度 $O(n\log n)$。

## Code

```cpp
const int N = 2e5 + 5;
struct V {
	int x, y, id;
	friend bool operator < (V u, V v) {
		return u.x < v.x;
	}
}; PQ<V> q[2];
int sx = 1, sy = 1;
int h, w, n, px[N], py[N];
bool vis[N];
void sol() {
	cin >> h >> w;
	cin >> n;
	F(i, 1, n) {
		int x, y; cin >> x >> y;
		q[0].push({x,y,i});
		q[1].push({y,x,i});
	}
	F(i, 1, n) {
		bool flag = 0;
		while (!q[0].empty()) {
			V u = q[0].top(); 
			if (u.x < h-sx+1) break;
			q[0].pop();
			if (vis[u.id]) continue;
			if (u.x == h-sx+1) {
				vis[u.id] = 1;
				px[u.id] = sx, py[u.id] = sy;
				sy += u.y;
				flag = 1;
				break;
			}
		}
		if (flag) continue;
		while (!q[1].empty()) {
			V u = q[1].top(); 
			if (u.x < w-sy+1) break;
			q[1].pop();
			if (vis[u.id]) continue;
			if (u.x == w-sy+1) {
				vis[u.id] = 1;
				px[u.id] = sx, py[u.id] = sy;
				sx += u.y;
				flag = 1;
				break;
			}
		}
		
	} 
	F(i, 1, n) cout << px[i] << ' ' << py[i] << '\n';
}
```

---

### 题解 8：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：cjx1585（UID 985360）
- 发布时间：2026-02-16 06:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ix0z90p7

由于分巧克力时的限制：分割后都是矩形，以及将其中一块放到桌面上，可知桌上的那块巧克力一定是 $n$ 块巧克力之一，而且它的高或宽一定与该次操作前手上的巧克力相同。

至此，就是代码实现了。分别按照高和宽作为第一关键字排序原数组，得到两个新数组或优先队列。然后模拟每次操作，先找到高最大的，若其与当前剩余矩形高相同，则修改剩余矩形的宽；否则同理对宽进行操作并记录答案。需要注意的是排除已记录的。最后输出。
::::info[代码]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
int n,h,w;
struct code{
	int x,y,id;
}a[N],b[N];
bool f[N];
bool cmp1(code l,code r){
	return l.x>r.x;
}
bool cmp2(code l,code r){
	return l.y>r.y;
}
pair<int,int>v[N];
int main(){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	cin>>h>>w>>n;
	for(int i=1;i<=n;++i){
		cin>>a[i].x>>a[i].y;
		a[i].id=i;b[i]=a[i];
	}
	sort(a+1,a+1+n,cmp1);
	sort(b+1,b+1+n,cmp2);
	int p=1,q=1,xx=1,yy=1;
	for(int i=1;i<=n;++i){
		while(p<=n&&f[a[p].id])++p;
		if(p<=n&&a[p].x==h){
			v[a[p].id]=make_pair(xx,yy);
			yy+=a[p].y;
			w-=a[p].y;
			f[a[p].id]=1;
			++p;
			continue;
		}
		while(q<=n&&f[b[q].id])++q;
		if(q<=n&&b[q].y==w){
			v[b[q].id]=make_pair(xx,yy);
			xx+=b[q].x;
			h-=b[q].x;
			f[b[q].id]=1;
			++q;
		}
	}
	for(int i=1;i<=n;++i)cout<<v[i].first<<' '<<v[i].second<<'\n';
	return 0;
}
```
::::

---

### 题解 9：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-02-16 08:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hshwap1q

神秘诈骗题。

## 思路
考虑每一次只会切成两半，所以要么长不变，要么宽不变。于是考虑寻找每一次切下来的是哪一块，然后把它放到最左边或最右边即可。

## 代码
```cpp
const int INF=1e18;
inline int read()
{
	int x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}
const int N=5e5+8;
int H,W,n,x,y;
int h[N],w[N],vis[N];
int ansx[N],ansy[N];
map<int,queue<int> > qh,qw;
signed main()
{
	H=read();W=read();n=read();
	for(int i=1;i<=n;i++) 
	{
		h[i]=read(),w[i]=read();
		qh[h[i]].push(i);
		qw[w[i]].push(i);
	}
	x=y=1;//求位置
	while(H>0&&W>0)
	{
		while(!qh[H].empty()&&vis[qh[H].front()]) qh[H].pop();	
		if(!qh[H].empty())
		{
			int tmp=qh[H].front();
			qh[H].pop();
			ansx[tmp]=x,ansy[tmp]=y;	
			W-=w[tmp];y+=w[tmp];
			vis[tmp]=1;
		}
		else
		{
			while(!qw[W].empty()&&vis[qw[W].front()]) qw[W].pop();
			int tmp=qw[W].front();
			qw[W].pop();
			ansx[tmp]=x,ansy[tmp]=y;
			H-=h[tmp];x+=h[tmp];
			vis[tmp]=1;
		}
	}
	for(int i=1;i<=n;i++)
		cout<<ansx[i]<<" "<<ansy[i]<<'\n'; 
	return 0;
}
```

---

### 题解 10：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：KinoHimari（UID 1280959）
- 发布时间：2026-02-16 17:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ozsbu8p4

# [ABC445-D](https://atcoder.jp/contests/abc445/tasks/abc445_d)

有一块长 $H$ 宽 $W$ 的矩形巧克力。重复 $n - 1$ 次操作，每次将手中的矩形划分为两个子矩形，然后将其中一块放到桌子上。最终产生了 $n$ 块巧克力碎片，每个子矩形的长宽均给出。

现在需要在不旋转任何子矩形的情况下，将它们拼成长 $H$ 宽 $W$ 的矩形，子矩形之间不能重叠。输出每个子矩形左上角的位置，任意给出一组解。

$1 \le H, W \le 10^9, 2 \le n \le 2 \times 10 ^5, 1 \le h_i \le H, 1 \le w_i \le W$.

---

开题时感觉非常棘手。后来发现题目给出了一个重要性质：在任意时刻，都存在至少一个子矩形的长或宽与当前目标矩形相等。这个子矩形就是划分当前目标矩形时放在桌子上的那块。

对于这个子矩形，可以将其放在目标矩形的左上角，那么它就会完整填充若干行 / 列，于是原目标被划分成了一个更小的目标；只到最后只剩下一个矩形。

具体实现时可以把每个子矩形都按照 $h$ 和 $w$ 降序排序，不断与当前目标矩形比较。若 $h_i = H$，令 $W \leftarrow W - w_i$，并将 $i$ 标记为使用；否则判断 $w_i = W$，操作类似。

自己写的时候开了两个优先队列，std 的方法好像更简单，最开始排一次序就可以了。

---

[Submission #73320807 - AtCoder Beginner Contest 445](https://atcoder.jp/contests/abc445/submissions/73320807)

```cpp
#include<bits/stdc++.h>
#define ll long long
#define QWQ cout << "qwq\n"
#define endl cout << "\n"
#define st first
#define nd second
#define pii pair<int, int>
#define mkpair make_pair
#define y1 myy1
using namespace std;
ll read(){
	ll x = 0, f = 1;
	char ch = getchar();
	for(ch; ch < '0' || ch > '9'; ch = getchar()) if(ch == '-') f = -1;
	for(ch; ch >= '0' && ch <= '9'; ch = getchar()) x = x * 10 + ch - '0';
	return x * f;
}
constexpr int INF = 1e9, N = 2e5 + 5;
int H, W, n, x1, y1;
struct choco_h{
	int h, w, id;
	bool operator < (const choco_h& x) const{
		return h < x.h;
	}
}a[N];
struct choco_w{
	int h, w, id;
	bool operator < (const choco_w& x) const{
		return w < x.w;
	}
};
bool flag[N];
priority_queue<choco_h> hh;
priority_queue<choco_w> hw;
pii ans[N];
int main(){
	H = read(), W = read(), n = read();
	for(int i = 1; i <= n; i++){
		a[i].h = read(), a[i].w = read(), a[i].id = i;
		hh.push({a[i].h, a[i].w, a[i].id});
		hw.push({a[i].h, a[i].w, a[i].id});
	}
	x1 = 1, y1 = 1;
	int cnt = n;
	while(cnt){
		if(hh.top().h == H){
			while(flag[hh.top().id]) hh.pop();
			if(hh.top().h == H){
				auto [h, w, id] = hh.top(); hh.pop();
				flag[id] = 1;
				W -= w;
				cnt--;
				ans[id] = mkpair(x1, y1);
				y1 += w;
			}
		}
		if(hw.top().w == W){
			while(flag[hw.top().id]) hw.pop();
			if(hw.top().w == W){
				auto [h, w, id] = hw.top(); hw.pop();
				flag[id] = 1;
				H -= h;
				cnt--;
				ans[id] = mkpair(x1, y1);
				x1 += h;
			}
		}
	}
	for(int i = 1; i <= n; i++) cout << ans[i].st << ' ' << ans[i].nd << '\n';
	return 0;
}
```

---

### 题解 11：题解：AT_abc445_d [ABC445D] Reconstruct Chocolate

- 作者：gukecheng（UID 1352198）
- 发布时间：2026-02-16 12:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jnawf3qe

很明显，根据题意，每一次将巧克力分成两半的时候，放到桌子上的那一块，要么和本来巧克力的长相同，要么和本来巧克力的宽相同，所以可以先分别开两个结构体，有长，宽和第几个巧克力三个变量，然后重载运算符，接着就可以用 set 来模拟了。

但现在我们还有一个问题，就是怎么判断每块巧克力的位置呢？我们可以默认让巧克力放在左上角，再处理一下就行了，具体可以看代码：

```cpp
#include<bits/stdc++.h>
using namespace std;

struct node1{
	int h,w,id;
	bool operator <(const node1& dis)const{
		if(h==dis.h)
		{
			if(w==dis.w) return id>dis.id;
			return w>dis.w;
		}
		return h>dis.h;
	}
};
struct node2{
	int h,w,id;
	bool operator <(const node2& dis)const{
		if(w==dis.w)
		{
			if(h==dis.h) return id>dis.id;
			return h>dis.h;
		}
		return w>dis.w;
	}
};
set<node1>st1;
set<node2>st2; 
int hh[200010],ww[200010],ansh[200010],answ[200010];
int main()
{
	int h,w,n;
	scanf("%d%d%d",&h,&w,&n);
	for(int i=1;i<=n;i++)
	{
		int h,w;
		scanf("%d%d",&h,&w);
		hh[i]=h,ww[i]=w;
		st1.insert({h,w,i});
		st2.insert({h,w,i});
	}
	int m=n;
	while(n)
	{
		if((*st1.begin()).h==h)
		{
			w-=(*st1.begin()).w;
			ansh[((*st1.begin()).id)]=1;
			answ[((*st1.begin()).id)]=w+1; 
			st2.erase({(*st1.begin()).h,(*st1.begin()).w,(*st1.begin()).id});
			st1.erase(st1.begin());
		}
		else if((*st2.begin()).w==w)
		{
			h-=(*st2.begin()).h;
			ansh[((*st2.begin()).id)]=h+1;
			answ[((*st2.begin()).id)]=1; 
			st1.erase({(*st2.begin()).h,(*st2.begin()).w,(*st2.begin()).id});
			st2.erase(st2.begin()); 
			
		}
		n--;
	}
	for(int i=1;i<=m;i++) printf("%d %d\n",ansh[i],answ[i]);
	return 0;
}


```

---

