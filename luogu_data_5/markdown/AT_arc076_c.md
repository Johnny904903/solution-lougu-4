# AT_arc076_c [ARC076E] Connected?

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc076_c

## 题目描述

すぬけ君正在玩一个益智游戏。在这个益智游戏中，有一个 $R \times C$ 的矩形棋盘，棋盘上分别写有 $1$ 到 $N$ 的每个整数各 $2$ 次。整数 $i$ 写在坐标 $(x_{i,1}, y_{i,1})$ 和 $(x_{i,2}, y_{i,2})$ 上。

すぬけ君的目标是，对于所有 $1$ 到 $N$ 的整数，将写有相同整数的两个格子用曲线连接起来。此时，曲线不能超出矩形的边界，也不能彼此相交。

请判断能否做到上述目标。

## 输入格式

输入以下格式，通过标准输入给出。

> $R$ $C$ $N$ $x_{1,1}$ $y_{1,1}$ $x_{1,2}$ $y_{1,2}$ ⋯ $x_{N,1}$ $y_{N,1}$ $x_{N,2}$ $y_{N,2}$

## 输出格式

如果すぬけ君能够达成目标，输出 `YES`；否则输出 `NO`。

## 样例

### 样例输入 #1

```text
4 2 3
0 1 3 1
1 1 4 1
2 0 2 2
```

### 样例输出 #1

```text
YES
```

### 样例输入 #2

```text
2 2 4
0 0 2 2
2 0 0 1
0 2 1 2
1 1 2 1
```

### 样例输出 #2

```text
NO
```

### 样例输入 #3

```text
5 5 7
0 0 2 4
2 3 4 5
3 5 5 2
5 5 5 4
0 3 5 1
2 2 4 4
0 5 4 1
```

### 样例输出 #3

```text
YES
```

### 样例输入 #4

```text
1 1 2
0 0 1 1
1 0 0 1
```

### 样例输出 #4

```text
NO
```

## 提示

## 限制条件

- $1 \leq R, C \leq 10^8$
- $1 \leq N \leq 10^5$
- $0 \leq x_{i,1}, x_{i,2} \leq R\ (1 \leq i \leq N)$
- $0 \leq y_{i,1}, y_{i,2} \leq C\ (1 \leq i \leq N)$
- 给定的任意两个点都不同
- 所有输入均为整数

## 样例解释 1

![示意图](https://atcoder.jp/img/arc076/hogehogehoge.png) 如上图所示，可以将每对整数相同的点用曲线连接起来，从而达成目标。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ARC076C 题解

- 作者：Xy_top（UID 637796）
- 发布时间：2023-10-20 19:30
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/g9o9q9le

独立想出的一道题，感觉很妙。

把所有对点分为以下三种：

1. 两个点都在边上

2. 一个点在边上，一个点在矩形里。

3. 两个点都在矩形里。

结论就是如果所有 $1$ 号点之间用曲线连接会有交，那么就是 ``NO``，否则为 ``YES``。

也就是说 $2$ 号点和 $3$ 号点不会对答案造成影响？可以感性理解下。

如果有任意一个点不在边上，那它就不会完全把路给堵死，这样的话每次都能找到一条路，而对于两个点都在边上的点对它一定会把矩形切开，也就是把路堵死。

如果你还是不懂，我可以说下我构造的办法。

先取若干对点，只有一对点两个都在边上，其余的都是 $2$ 号或者 $3$ 号。

然后从 $2$ 一直到后面所有的点找到一条路径把这对点连起来，注意这一定能找到一条路径的，如果找不到就是你不够仔细，最后再把 $1$ 连起来即可。

多模拟几遍，你就理解这个结论了吧。

然后再来考虑只有 $1$ 号点的情况，显然有如果两对 $1$ 号点是互相交错的情况，那么就一定会有曲线相交也就一定无解了。

这个怎么维护呢？我们将每对在边上的点拍平成一个序列，然后就是查是否满足所有区间要么互不相交要么包含，这个可以排序后维护，我写的是动态开点线段树。

代码：

```cpp
#include <bits/stdc++.h>
#define x1 x_
#define y1 y_
#define int long long
#define For(i, a, b) for (int i = (a); i <= (b); i ++)
#define foR(i, a, b) for (int i = (a); i >= (b); i --)
using namespace std;
int r, c, n;
int x1, y1, x2, y2;
bool checkx (int x) {return (x == 0 || x == r);}
bool checky (int y) {return (y == 0 || y == c);}
int fun (int x, int y) {
	if (x == 0) return y + 1;
	if (y == c) return c + x + 1;
	if (x == r) return r + c + 1 + c - y;
	if (y == 0) return 2 * c + r + 1 + r - x;
}
struct Node {int x, y;}a[100005];
bool cmp (Node n1, Node n2) {return n1.x < n2.x || n1.x == n2.x && n1.y > n2.y;}
int rt, cnt, cnt_;
int s[3000005], ls[3000005], rs[3000005];
void add (int l, int r, int &k, int x) {
	if (!k) k = ++ cnt;
	++ s[k];
	if (l == r) return;
	int mid = l + r >> 1;
	if (x <= mid) add (l, mid, ls[k], x);
	else add (mid + 1, r, rs[k], x);
}
int query (int l, int r, int k, int x, int y) {
	if (!k) return 0;
	if (l == r) return s[k];
	int mid = l + r >> 1, res = 0;
	if (x <= mid) res += query (l, mid, ls[k], x, y);
	if (y > mid) res += query (mid + 1, r, rs[k], x, y);
	return res;
}
void solve () {
	cin >> r >> c >> n;
	For (i, 1, n) {
		cin >> x1 >> y1 >> x2 >> y2;
		if ( (checkx (x1) || checky (y1) ) && (checkx (x2) || checky (y2) ) ) {
			a[++ cnt_].x = fun (x1, y1);
			a[cnt_].y = fun (x2, y2);
			if (a[cnt_].x > a[cnt_].y) swap (a[cnt_].x, a[cnt_].y);
		}
	}
	int cnt = 0;
	sort (a + 1, a + cnt_ + 1, cmp);
	For (i, 1, cnt_) {
		add (1, 400000000, rt, a[i].y);
		if (query (1, 400000000, rt, a[i].x + 1, a[i].y - 1) ) {
			cout << "NO";
			return;
		}
	}
	cout << "YES";
}
signed main () {
	int _ = 1;
//	cin >> _;
	while (_ --) {
		solve ();
		cout << '\n';
	}
	return 0;
}
```

---

### 题解 2：[ARC076E] Connected? 题解

- 作者：zhanglile（UID 718392）
- 发布时间：2023-07-22 13:35
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/dkdycczj

# 分析
不难发现题目给出的线可以分成三种:  
1. 两点都不在边框上。
2. 一点在边框上。
3. 两点都在边框上。  
又因为题目给出的线是曲线所以第 $1$ 种和第 $2$ 种对答案没有影响，所以我们只需要讨论第 $3$ 种。   


------------

第一种情况。
![](https://cdn.luogu.com.cn/upload/image_hosting/sn56sl57.png)
第二种情况。
![](https://cdn.luogu.com.cn/upload/image_hosting/c238wcod.png)


------------

~~随便~~画两个图就可以发现只要没有两条线相交，那么这个图就是合法的。  
我们再把每条线的两端标上序号。

![](https://cdn.luogu.com.cn/upload/image_hosting/xpe1ux1i.png)
就能发现一个序列  $112332$  
是不是很像括号序列  $ \texttt{( ) ( ( ) )}$  
那么我们只需要判断这个序列是不是合法的括号序列就能找出答案。  
这不就是  [$P1944$  最长括号匹配 ](https://www.luogu.com.cn/problem/P1944) 的简化版。
# code:
```cpp
#include<bits/stdc++.h>
#define int long long
#define R read()
#define P printf
using namespace std;
inline int read(){
	int x = 0,f = 1;char ch = getchar();
	while(ch < '0' || ch > '9'){if(ch == '-')f = - f;ch = getchar();}
	while(ch >= '0' && ch <= '9'){x = x * 10 + ch - 48;ch = getchar();}
	return x * f;

} 
int n, m, p, st[1000005], top, tot;
struct node{
	int x, y, id, l;//分别表示 x 坐标 y 坐标编号顺时针离起点的距离 
}a[1000005];
bool cmp(node a, node b){return a.l < b.l;}
int len(int x,int y){
	if(y == 0) return x;//在左边 
	if(x == n) return n + y;//在下边 
	if(y == m) return n + m + n - x;//在右边 
	return n + m + n + m -y;//在上边 
}
signed main(){
	n = R;m = R;p = R;
	for(int i = 1;i <= p;++ i){
	 	int x1 = R, y1 = R, x2 = R, y2 = R;
	 	if(! ((x1 == 0 || y1 == 0 || x1 == n || y1 == m) && (x2 == 0 || y2 == 0 || x2 ==n || y2 == m))) continue; //排除第 1,2 种情况 
		a[++ tot] = node {x1, y1, i, len(x1, y1)};
		a[++ tot] = node {x2, y2, i, len(x2, y2)};
	}
	sort(a + 1, a + tot + 1, cmp);
	for(int i = 1;i <= tot;++ i)//使用栈判断序列合法 
		if(st[top] == a[i].id) -- top;
		else st[++ top] = a[i].id;
	if(top) P("NO");
	else P("YES");//朴实无华的输出 
	return 0;
}
```
蒟蒻第一次写题解，求过！

---

### 题解 3：题解 AT2644 【Connected?】

- 作者：吾乃会虎（UID 34883）
- 发布时间：2019-12-17 19:59
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/mjbb7jcq

## 简单阐述

我们可以这样做：

1. 找出所有**两个端点都在边界上的曲线**
2. 将这些曲线的端点提出来，**按在边界上的位置顺时针／逆时针排列**
3. 将每条曲线先出现的端点看成左括号，后出现的端点看成右括号，进行两两不同的括号的括号匹配
4. 如果能匹配，输出`YES`，否则输出`NO`

## 详细证明

首先我们可以发现，**只有两个端点都在边界上，这条曲线才会对答案有影响**

为什么？我们可以发现，**如果有一条曲线的至少一个端点不在边界上，那么我们总有办法让其他曲线都绕过这条曲线**，就像这样：

![](https://cdn.luogu.com.cn/upload/image_hosting/6ssh31tw.png)

~~只是迈斯纳效应的图比较像才用这张图的~~

问题是如何判断有效曲线是否有解

可以发现，有解性只与这些曲线端点的相对位置有关，因此我们可以把这个长方形变成圆形，然后变成半平面，像这样：

![](https://cdn.luogu.com.cn/upload/image_hosting/8eu8pizo.png)

看到上面这个图你想到了什么？括号匹配！

由于这些端点两两对应，并且**这些曲线有交点当且仅当两个曲线的端点的位置是交错的**（如上图），因此这个就相当于问这些端点是否匹配但不相交，也就是括号匹配了！

下面是代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n = 0, r = 0, c = 0;
pair<int, int> hav[100500];
pair<int, int> bat[100500];
bool vis[100500];
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> r >> c >> n;
	for(int i = 1; i <= n; i++)
	{
		int x1 = 0, y1 = 0, x2 = 0, y2 = 0;
		cin >> x1 >> y1 >> x2 >> y2;
        //如果有端点不在边界上，跳过此点
		if(x1 != 0 && x1 != r && y1 != 0 && y1 != c) { i--, n--; continue; }
		if(x2 != 0 && x2 != r && y2 != 0 && y2 != c) { i--, n--; continue; }
        //算出两个端点在边框上的位置（这里是以原点为起点，逆时针计算的）
		int t1 = 0, t2 = 0;
		if(y1 == 0) t1 = x1; else if(x1 == r) t1 = r + y1; else if(y1 == c) t1 = 2 * r + c - x1; else t1 = 2 * (r + c) - y1;
		if(y2 == 0) t2 = x2; else if(x2 == r) t2 = r + y2; else if(y2 == c) t2 = 2 * r + c - x2; else t2 = 2 * (r + c) - y2;
		if(t1 > t2) swap(t1, t2); //多此一举
		hav[i] = make_pair(t1, t2);
	}
    //记录所有端点的位置
	for(int i = 1, j = 0; i <= n; i++)
		bat[++j] = make_pair(hav[i].first, i), bat[++j] = make_pair(hav[i].second, i);
	sort(bat + 1, bat + n * 2 + 1);
	stack<int> whi;
	for(int j = 1; j <= 2 * n; j++)
	{
		pair<int, int> x = bat[j];
		if(not vis[x.second]) whi.push(x.second), vis[x.second] = true; //如果是左括号
		else
		{
            //如果是右括号
			if(whi.top() != x.second) return (puts("NO"), 0); //括号不能匹配
			else whi.pop();
		}
	}
	puts("YES");
	return 0;
}
```

---

### 题解 4：题解：AT_arc076_c [ARC076E] Connected?

- 作者：Crazyouth（UID 766339）
- 发布时间：2025-10-05 16:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z1mhzzig

使用调整法不难发现只有两边都在边界上的点对才会对答案造成影响。我们发现目标等价于每次删除没有交别的线的一条线，等价于对 $n$ 种括号进行括号匹配，判断能否进行合法匹配即可。

---

### 题解 5：题解：AT_arc076_c [ARC076E] Connected?

- 作者：hsr_ray（UID 719854）
- 发布时间：2024-03-20 23:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/n5f0w21g

# [ARC076E] Connected? 题解
这道题并不难想到思路，只是代码实现起来比较困难。

~~本蒟蒻写了4个小时~~

## 题意
有 $2n$ 个点，每两个点数字相同，坐标分别为 $(x_i,y_i),(x_{i+1},y_{i+1})$。

连接数字相同的两个点，使连接点的线不会交叉。
### 一组样例
```
4 2 3
0 1 3 1
1 1 4 1
2 0 2 2
```

模拟出来后长这样。

![](https://cdn.luogu.com.cn/upload/image_hosting/qlyzm86y.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

## 思路分析

我们发现在边框内的两个相同数字的点一定可以通过某种方法被连接（如上图中编号为1的节点）。

所以我们考虑边框上的点怎么办？

思考后发现，边框上的点可以被拉直成一条数轴，在数轴上如果所有两个节点的连线没有交叉，就是可行的（如下图①就是可行的，但图②就是不可行的）。

![](https://cdn.luogu.com.cn/upload/image_hosting/q070wlwo.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

所以我们可以先统计出所有在边上的节点，再用栈像括号匹配那样处理。

## code

```cpp
#include<stack>
#include<cstdio>
#include<algorithm>
using namespace std;
int n,m,k;
struct node{
	int x,y,id;
}arr[1000005],brr[1000005];
int cnt=0,tyx=0;
stack<int> stk;
int vis[1000005],lzh[1000005];
bool cmp(node x,node y){
	if(x.x==y.x) return x.y<y.y;
	return x.x<y.x;
}
void Add(int x,int y,int i){arr[++cnt].x=x,arr[cnt].y=y,arr[cnt].id=i;}
int main(){
	scanf("%d%d%d",&n,&m,&k);
	for(int i=1;i<=k;i++){
		int x,y,a,b;
		scanf("%d%d%d%d",&x,&y,&a,&b);
		if(((x==0||x==n)||(y==0||y==m))&&((a==0||a==n)||(b==0||b==m))) Add(x,y,i),Add(a,b,i);//输入数据并判断合法性，只有两个顶点都在边框上才加
	}
	sort(arr+1,arr+1+cnt,cmp);//先按x坐标排序
	for(int i=1;i<=cnt;i++) if(arr[i].x==0&&lzh[i]==0) brr[++tyx]=arr[i],lzh[i]=1;
	for(int i=1;i<=cnt;i++) if(arr[i].y==m&&lzh[i]==0) brr[++tyx]=arr[i],lzh[i]=1;
	for(int i=cnt;i>=1;i--) if(arr[i].x==n&&lzh[i]==0) brr[++tyx]=arr[i],lzh[i]=1;
	for(int i=cnt;i>=1;i--) if(arr[i].y==0&&lzh[i]==0) brr[++tyx]=arr[i],lzh[i]=1;
  	//遍历四条边上的点，将其按顺时针排序
	for(int i=1;i<=tyx;i++){
		if(!vis[brr[i].id]) stk.push(brr[i].id),vis[brr[i].id]=1;
		else if(!stk.empty()) if(stk.top()!=brr[i].id){puts("NO");return 0;}else stk.pop();
	}
  	//括号匹配
	if(stk.empty()) puts("YES");
	else puts("NO");

	return 0;
}
```

---

### 题解 6：题解 AT2644 【Connected?】

- 作者：Ebola（UID 20158）
- 发布时间：2018-10-16 18:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0irbih4x

发现对于一个数字，若它不在边界上，那他一定可以挨着边界绕来绕去连上另一个数字，所以我们只需考虑边界上的数字即可，其它直接忽略

然后发现神奇的事情：把边界拆开，然后做两两匹配，若匹配连线出现交叉，那必然无法完成任务。于是只要把边界按顺序拆开来，维护一个栈做类似括号匹配的事情，就解决了这道题

边界上的数字我是用4个vector来存的，似乎有人用什么哈希的方法去搞也可以

```cpp
#include<bits/stdc++.h>
using namespace std;

const int S=(1<<20)+5;
char buf[S],*H,*T;
inline char Get()
{
    if(H==T) T=(H=buf)+fread(buf,1,S,stdin);
    if(H==T) return -1;return *H++;
}
inline int read()
{
    int x=0,fg=1;char c=Get();
    while(!isdigit(c)) c=Get();
    while(isdigit(c)) x=x*10+c-'0',c=Get();
    return x;
}

const int N=100010;
typedef pair<int,int> pii;
vector<pii> a[5];
stack<int> st;
bool vis[N];
int R,C,n;

pii check(int x,int y)
{
    if(x==0) return pii(1,y);
    if(y==C) return pii(2,x);
    if(x==R) return pii(3,y);
    if(y==0) return pii(4,x);
    return pii(0,0);
}

int main()
{
    int x1,y1,x2,y2;pii d1,d2;
    R=read();C=read();n=read();
    for(int i=1;i<=n;i++)
    {
        x1=read();y1=read();x2=read();y2=read();
        d1=check(x1,y1);d2=check(x2,y2);
        if(!d1.first||!d2.first) continue;
        a[d1.first].push_back(pii(d1.second,i));
        a[d2.first].push_back(pii(d2.second,i));
    }
    sort(a[1].begin(),a[1].end());
    sort(a[2].begin(),a[2].end());
    sort(a[3].begin(),a[3].end(),[](pii x,pii y){return x>y;});
    sort(a[4].begin(),a[4].end(),[](pii x,pii y){return x>y;});
    for(int i=1;i<=4;i++)for(pii x : a[i])
    {
        int y=x.second;
        if(!vis[y]) st.push(y),vis[y]=1;
        else if(st.top()!=y) return !puts("NO");
        else st.pop();
    }
    puts("YES");
    return 0;
}
```

---

### 题解 7：题解：AT_arc076_c [ARC076E] Connected?

- 作者：tyx9192596（UID 705446）
- 发布时间：2024-03-20 14:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lwlfbmds

经过观察后发现，只有两个点都在边线上才可以影响答案，其他的都可以绕过去。  
所以，可以从坐标 $ (0,0) $ 断开边框线，将二维坐标映射到一条线（具体见代码注释），再用 stack 判断是否有重合情况即可。

代码：（请勿复制，维护社区风气）
```cpp
#include<bits/stdc++.h>
using namespace std;
long long r,c,n,_t_x1[100005],_t_y1[100005],_t_x2[100005],_t_y2[100005];
stack<long long> st;
struct lyt{
	long long d,id;
}t[200005];
bool operator<(lyt A,lyt B){
	return A.d<B.d;
}
int main(){
	scanf("%lld%lld%lld",&r,&c,&n);
	for(int i=1;i<=n;i++){
		scanf("%lld%lld%lld%lld",&_t_x1[i],&_t_y1[i],&_t_x2[i],&_t_y2[i]);
		if(((_t_x1[i]!=0&&_t_x1[i]!=r)&&(_t_y1[i]!=0&&_t_y1[i]!=c))||((_t_x2[i]!=0&&_t_x2[i]!=r)&&(_t_y2[i]!=0&&_t_y2[i]!=c))){
			n--;i--;
		}
	}
  //二维坐标xy映射至直线坐标d
	for(int i=1;i<=n;i++){
      //第一个点
		if(_t_x1[i]==0){
          //在左边线上的点
			t[i].d=_t_y1[i];
		}
		if(_t_y1[i]==c){
          //在上边线上的点
			t[i].d=_t_x1[i]+c;
		}
		if(_t_x1[i]==r){
          //在右边线上的点
			t[i].d=r+c+c-_t_y1[i];
		}
		if(_t_y1[i]==0){
          //在下边线上的点
			t[i].d=r+c+c+r-_t_x1[i];
		}
		t[i].id=i;
      //第二个点
		if(_t_x2[i]==0){
          //在左边线上的点
			t[i+n].d=_t_y2[i];
		}
		if(_t_y2[i]==c){
          //在上边线上的点
			t[i+n].d=_t_x2[i]+c;
		}
		if(_t_x2[i]==r){
          //在右边线上的点
			t[i+n].d=r+c+c-_t_y2[i];
		}
		if(_t_y2[i]==0){
          //在下边线上的点
			t[i+n].d=r+c+c+r-_t_x2[i];
		}
		t[i+n].id=i;
	}
	sort(t+1,t+2*n+1);
	for(int i=1;i<=2*n;i++){
		if(st.size()&&st.top()==t[i].id){
			st.pop();
		}else{
			st.push(t[i].id);
		}
	}
	if(st.size())printf("NO");
	else printf("YES");
	return 0;
}
```

---

### 题解 8：AT_arc076_c [ARC076E] Connected? 题解

- 作者：skyskyCCC（UID 541739）
- 发布时间：2023-12-23 14:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lsjponjv

## 前言。
远古 ARC 题选做。这道题是一个乱搞的结论题。
## 分析。
首先我们对于连线这个东西显然不好维护，对于整个的网格我们也没有办法去将所有维护的连线判断相交，那么实际上我们可以转换一下：把这个连线看作一个类似切割的操作，连出一条线段就是把这个平面切开，然后如果两个部分不相连了那么就说明不存在一对点分别存在于两个部分。

这样转化一下之后做法就很显然，我们只要考虑那些两个点都在边界上的两元组 $\left(x,y\right)$ 就好了，只要这些点之间的连边不存在交点，整个网格就一定有解了。显然一旦连了一对边界上的两元组，就会将其所在的平面部分分成两个独立的部分，而且它们之间不连通。所以我们可以考虑从网格的左上角开始，沿着边界转一圈，按顺序将沿路上所有的点列成一排，如果说一对点之间夹有不完整的一个边界上的点（上文中的两元组），因为其中一个点将平面分成两个部分，另一个边界上的两元组的两个点必定会被分在两个不同的部分，此时就是无解。

代码如下，仅供参考：
```
#include<iostream>
#include<algorithm>
using namespace std;
const int mod=1e8+1;
int r,c,n,x1,x2,y_1,y2;
int tot,sum1,sum2;
int flag,ans[500005];
struct node{
	int num,id;
}a[500005];
int work(int x,int y){
	if(x==1){
	    return y;
	}
	if(y==c){
	    return x+mod;
	}
	if(x==r){
	    return c-y+1+mod*2;
	}
	if(y==1){
	    return r-x+1+mod*3;
	}
	return -1;
}
bool cmp(node x,node y){
	return x.num<y.num;
}
int main(){
	cin>>r>>c>>n;
	r++;
	c++;
	for (int i=1;i<=n;i++){
		cin>>x1>>y_1>>x2>>y2;
		x1++;
		y_1++;
		x2++;
		y2++;
		sum1=work(x1,y_1);
		sum2=work(x2,y2);
		if(sum1==-1||sum2==-1){
		    continue;
		}
		tot++;
		a[tot].num=sum1;
		a[tot].id=i;
		tot++;
		a[tot].num=sum2;
		a[tot].id=i;
	}
	sort(a+1,a+1+tot,cmp);
	for (int i=1;i<=tot;i++){
		if(ans[flag]==a[i].id){
			flag--;
		}
		else{
			flag++;
			ans[flag]=a[i].id;
		}
	}
	(flag)?cout<<"NO\n":cout<<"YES\n";
	return 0;
}
```
## 后记。
大家如有疑问，可以在评论区提出，我会尽力解答的。

---

### 题解 9：[ARC076C] Connected?

- 作者：Tenshi（UID 138960）
- 发布时间：2022-04-01 23:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ghgc5g44

## 分析

一道有意思的思维题。

首先，玩一下样例，可以发现对于一组点，如果存在一个点不在边界上，那么这组点对结果不会造成影响（~~如果样例玩不出结论那就自己造几组再画画~~）。

接下来，对于边界上的若干组点，如果将它们抽象成括号序列，那么可以发现：给出的点合法**当且仅当**括号序列合法。

最后的问题是：如何将给出的若干组点转化为一个序列。

很直观的想法是对这些点进行极角排序，但这样会炸精度。

那么考虑直接沿着矩形对点进行赋值：以 $(0, c)$ 点为起点，沿着**逆时针**赋值即可。

~~自认为代码写得十分简洁易懂~~

```cpp
#include<bits/stdc++.h>
using namespace std;

#define debug(x) cerr << #x << ": " << (x) << endl
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define dwn(i,a,b) for(int i=(a);i>=(b);i--)
#define pb push_back

#define x first
#define y second
using pii = pair<int, int>;

const int N=2e5+5;

int r, c, n;
int tot;
pii q[N];

bool In(int x, int y){
	if(!x || x==r || !y || y==c) return true;
	return false; 
}

int get(int x, int y){
	if(!x) return -y;
	if(!y) return x;
	if(x==r) return r+y;
	return r+c+(r-x);
}

int main(){
	cin>>r>>c>>n;
	rep(i,1,n){
		int x1, y1, x2, y2; cin>>x1>>y1>>x2>>y2;
		if(!In(x1, y1) || !In(x2, y2)) continue;
		q[++tot]={get(x1, y1), i};
		q[++tot]={get(x2, y2), i};
	}
	sort(q+1, q+1+tot);
	vector<int> stk;
	rep(i,1,tot){
		if(stk.size() && q[i].y==stk.back()) stk.pop_back();
		else stk.pb(q[i].y);
	}
	puts(stk.size()? "NO": "YES");
	return 0;
}
```

---

### 题解 10：题解 AT2644 【[ARC076C] Connected?】

- 作者：MSqwq（UID 247269）
- 发布时间：2021-01-04 19:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/te22qwzf

~~这是一道比较水的题目~~  
简而言之，先判断两个点是否都在这个矩形的边上，如果有一个不在边上说明就一定不会相交（可以自己画图验证一下）  
然后最后留下来的就是一些边上的点了，想想一下，所有点在四条边上是不是不好处理，所以我们考虑把它拉成一条直线  
然后在顺时针给在边上的每一个点标号，相同的一条边的编号相同，然后就有点类似括号匹配的题了，判断一下如果发生矛盾就是$NO$否则就是$YES$  
~~没啥好注意的随便写写就过了~~  
代码如下:
```
#include<bits/stdc++.h>
using namespace std;

long long r,c,n;
long long x1,x2,yy1,yy2;
long long cnt,v[500010];
stack<long long>s;

struct qwe
{
	long long v,id;
}a[500010];

bool q(long long x,long long y)
{
	if(x!=0&&x!=r&&y!=0&&y!=c)return false;
	return true;
}

long long work(long long x,long long y)
{
	if(x==0)return y;
	if(y==c)return c+x;
	if(x==r)return r+c+c-y;
	if(y==0)return 2*(r+c)-x;
}

bool cmp(qwe x,qwe y)
{
	return x.v<y.v;
}

void clean()
{
	memset(v,0,sizeof(v));
	while(!s.empty())s.pop();
}
int main()
{
	scanf("%lld%lld%lld",&r,&c,&n);
	for(int i=1;i<=n;i++)
	{
		scanf("%lld%lld%lld%lld",&x1,&yy1,&x2,&yy2);
		
		if(q(x1,yy1)&&q(x2,yy2))
		{
			a[++cnt].v=work(x1,yy1);
			a[cnt].id=i;
			
			a[++cnt].v=work(x2,yy2);
			a[cnt].id=i;		
		}
	}
	
	sort(a+1,a+1+cnt,cmp);
	clean();

	
	for(int i=1;i<=cnt;i++)
	{
		if(v[a[i].id]==0)
		{
			v[a[i].id]=1;
			s.push(a[i].id);
		}
		else
		{
			if(s.top()==a[i].id)s.pop();
			else 
			{
				cout<<"NO";
				return 0;
			}
		}
	}
	cout<<"YES";
}
```

---

