# AT_abc410_f [ABC410F] Balanced Rectangles

- 难度：提高+/省选−（difficulty=4）
- 标签：枚举, 前缀和, 根号分治
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc410_f

## 题目描述

给你一个 $H\times W$ 的网格 $S$，仅由 `#` 和 `.` 组成。

求其中有多少个矩形区域，其中 `#` 和 `.` 的个数相等。

形式化地，求满足以下条件的整数四元组 $(u,d,l,r)$ 的个数：
- $1\le u\le d\le H$
- $1\le l\le r\le W$
- $\sum\limits_{i=u}^d\sum\limits_{j=l}^r[S_{i,j}=$`#`$]=\sum\limits_{i=u}^d\sum\limits_{j=l}^r[S_{i,j}=$`.`$]$

## 输入格式

多组数据。第一行一个整数 $T(1\le T\le 2.5\times 10^4)$，表示数据组数。

对于每组数据：\
第一行两个整数 $H,W$。\
接下来 $H$ 行，每行一个长为 $W$ 的，由 `#` 和 `.` 组成的字符串 $S_i$。

保证单个测试点中，$\sum (HW)\le 3\times 10^5$。

## 输出格式

对于每组数据，输出一行一个整数表示答案。

## 样例

### 样例输入 #1

```text
3
3 2
##
#.
..
6 6
..#...
..#..#
#.#.#.
.###..
######
.###..
15 50
.......................#...........###.###.###.###
....................#..#..#..........#.#.#...#.#..
.................#...#####...#.....###.#.#.###.###
..................#..##.##..#......#...#.#.#.....#
...................#########.......###.###.###.###
....................#.....#.......................
.###........##......#.....#..#...#.####.####.##..#
#..#.........#......#.....#..#...#.#....#....##..#
#..#.........#......#.....#..#...#.#....#....##..#
#.....##...###..##..#.....#..#...#.#....#....#.#.#
#....#..#.#..#.#..#.#..##.#..#...#.####.####.#.#.#
#....#..#.#..#.####.#....##..#...#.#....#....#.#.#
#....#..#.#..#.#....#.....#..#...#.#....#....#..##
#..#.#..#.#..#.#..#.#....#.#.#...#.#....#....#..##
.##...##...####.##...####..#..###..####.####.#..##
```

### 样例输出 #1

```text
4
79
4032
```

## 提示

**样例解释**

样例包含三组测试数据。

对于第一组数据，满足条件的 $4$ 个四元组如下：
- $(1,2,2,2)$
- $(2,3,1,1)$
- $(2,2,1,2)$
- $(1,3,1,2)$

By @[chenxi2009](/user/1020063)

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：AT_abc410_f [ABC410F] Balanced Rectangles 题解

- 作者：Snow_Fairy（UID 902351）
- 发布时间：2025-06-15 12:00
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/m9fmmljp

## 前言
最近几场可以切 A~E 了，所以赛时没切掉 F。而且最最令人开心的是只 WA 了一个点的快感，可惜 Atcoder 不给部分分。

### 小细节
代码中可能出现的错误就放这里了，作者是用的数组和 `vector`，所以对使用 `map` 的家人们可能帮助不大。下文无特殊说明默认通过了样例（如果没过且思路正确可以留言让我帮你调）：

- 样例 RE 了。
  - 可能是数组下标访问到负数了，需要在进行统计时初始值赋值为 $H \times W$，因为如果整个矩形都是您定义为 $-1$ 的那个字符，就会炸掉。
  - 可能是数组开小了，请分析您数组访问时是否越界。
  - 还有可能是其他某些地方您写错了，导致 RE，包括其他地方的数组访问。
- WA $\times\ 4$，可能是您存储需要还原的下标没有存 $H \times W$，您可能觉得之后反正都要将其赋值为 $1$，没有必要，但是别忘了这题有多测，下一次访问时不一定还是这个位置。
- WA $\times\ 2$，可能是您存储需要还原的下标有问题，比如一开始加进容器的是 $H$ 而不是 $H \times W$。
- WA $\times\ 1$，可能是您跟我一样在最后将统计数组清空时是用 `int k = v.size() - 1`，然后进行操作再 `pop_back()`，再将变量的值减一，并且判的是 `while (k)`，那么改成 `while (k + 1)` 即可。

如果都没有问题，那么只有您自己调试了。

## 解题思路
由于题目要求选出一个矩形，使得里面包含 `.` 的数量等于 `#` 的数量，所以我们可以将 `.` 视为 $1$，`#` 视为 $-1$，问题就转化为了求内部所有元素之和为 $0$ 的矩形数量。

求解的话需要枚举矩形左上角和右下角再进行求和，于是一个 $\mathcal{O}(H^3W^3)$ 的超朴素算法就出来了。再使用前缀和优化一下可以做到 $\mathcal{O}(H^2W^3)$。

但是注意到数据范围 $HW \leq 3 \times 10^5$，显然 T 到下辈子，因此可以分讨一下。
- $H \leq W$，那我们可以预处理每一行的前缀和，枚举的时候只需要枚举 $H$，相较于枚举 $W$ 减少了一点时间复杂度，为 $\mathcal{O}(H^3W^2)$。
- $H > W$，那我们可以预处理每一列的前缀和，同理，时间复杂度为 $\mathcal{O}(H^2W^3)$。

看这样子应该不可以优化了，但是给我们提供了一种思路，如果可以做到 $O(HW \times \min(H,W))$ 的话是可以通过的。先考虑 $H = 1, W = 3\times 10^5$ 的情况，复杂度为 $\mathcal{O}(H^2W)$，显然不会超时，只有当 $H = \sqrt{3\times 10^5}, W = \sqrt{3\times 10^5}$ 才会变成 $\mathcal{O}(n \sqrt{n})$ 的时间复杂度（$n = 3\times 10^5$），但是也不会超时，因此我们有了一个大概的方向。

这里才是这道题目最不容易想到的地方吧。注意我说的是“吧”。我们还是跟上面一样进行分讨。
- $H \leq W$，那么我们就枚举 $u, d$ 表示矩形的第一行位于网格的第 $u$ 行，最后一行位于网格的第 $d$ 行。然后前缀和出每一列中 $u\sim d$ 行的和。  

  接着就到了重点，首先我们知道对于前缀和数组 $sum$，想要算第 $l$ 项到第 $r$ 项的和，只需要计算 $sum_r - sum_{l - 1}$ 即可，那么我们只需要保证 $sum_r - sum_{l - 1} = 0$ 就能满足题意（即第 $u$ 行到第 $d$ 行中第 $l$ 列到第 $r$ 列的和为 $0$），移项可得 $sum_r = sum_{l - 1}$，由于我们不关心 $l - 1$ 的值是多少，因此只需要前面存在 $sum_k = sum_r$ 即可，因此我们只需要再枚举一个 $j$，表示第 $j$ 列，如果 $res$ 出现过，就将答案增加出现次数个 $1$，再 $res \to res + sum_j$，注意第一次出现 $res = 0$ 时你的答案没有增加，所以需要特殊处理。
- $H > W$，同理，是需要将上一种情况的行变成列，列变成行即可。

最坏时间复杂度约为 $\mathcal{O}(HW\sqrt{HW})$。别忘了多测要清空还有 $res$ 可能为负数导致数组越界哦。

都看这么久了，别忘了三连哦！

CODE：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
string s[300010];
int sum[300010], cnt[600010];
vector<int> v;
signed main() {
	ios::sync_with_stdio(false);
	ios_base::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	int T;
	cin >> T;
	while (T--) {
		int n, m;
		cin >> n >> m;
		for (int i = 1; i <= n; i++) {
			cin >> s[i];
			s[i] = " " + s[i];
		}
		int ans = 0;
		if (n <= m) {
			for (int u = 1; u <= n; u++) {
				for (int j = 1; j <= m; j++) {
					sum[j] = 0;
				}
				for (int d = u; d <= n; d++) {
					for (int j = 1; j <= m; j++) {
						sum[j] += (s[d][j] == '.' ? 1 : -1);
					}
					cnt[n * m] = 1;
					v.push_back(n * m);
					int res = n * m;
					for (int j = 1; j <= m; j++) {
						res += sum[j];
						if (cnt[res]) {
							ans += cnt[res];
						}
						cnt[res]++;
						v.push_back(res);
					}
					for (int u : v) {
						cnt[u] = 0;
					}
					v.clear();
				}
			}
		} else {
			for (int l = 1; l <= m; l++) {
				for (int i = 1; i <= n; i++) {
					sum[i] = 0;
				}
				for (int r = l; r <= m; r++) {
					for (int i = 1; i <= n; i++) {
						sum[i] += (s[i][r] == '.' ? 1 : -1);
					}
					cnt[n * m] = 1;
					v.push_back(n * m);
					int res = n * m;
					for (int i = 1; i <= n; i++) {
						res += sum[i];
						if (cnt[res]) {
							ans += cnt[res];
						}
						cnt[res]++;
						v.push_back(res);
					}
					for (int u : v) {
						cnt[u] = 0;
					}
					v.clear();
				}
			}
		}
		cout << ans << "\n";
	}
	return 0;
}
```

---

### 题解 2：题解：AT_abc410_f [ABC410F] Balanced Rectangles

- 作者：chenxi2009（UID 1020063）
- 发布时间：2025-06-15 09:05
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/xym7fjgy

## 思路
这是把解法写在题目名字里了吗？/yiw

把 `#` 视作 $1$，把 `.` 视作 $-1$，所求即为元素和为 $0$ 的子矩阵的个数。

考虑如果 $H=1$ 怎么做，等价于求一个一维数组和为 $0$ 的区间个数，也就是数 $s_r-s_{l-1}=0$ 的数对 $(l,r)(l\le r)$ 的个数，转化为 $s_{l-1}=s_r$，开个桶实时记录 $s_x=i$ 的前缀和个数即可。时间复杂度 $O(W)$。

对于 $H>1$，尝试枚举子矩阵 $(u,d,l,r)$ 中的 $(u,d)$，求 $(l,r)$ 的对数，我们把每一列 $u$ 到 $d$ 行的和求出来，这就是 $H=1$ 时的问题，求每列一段的和求前缀和即可。时间复杂度 $O(H^2W)$。

看起来不能通过，我们令 $n=\max HW=3\times 10^5$，时间复杂度 $O(H^2W)=O(nW)$，我们当 $H>W$ 时交换行和列，时间复杂度就是 $O(n\min(H,W))$，最坏情况是 $O(n\sqrt{n})$，约为 $1.6\times 10^8$，实测可以通过。
## 代码
```cpp
#include<bits/stdc++.h>
#define gc getchar
#ifndef DEBUG
#define debug
#endif
using namespace std;
template<typename T>void read(T &x){x = 0;int f = 1;char c = gc();while(!isdigit(c)){if(c == '-') f = -1;c = gc();}while(isdigit(c)) x = x * 10 + c - '0',c = gc();x *= f;}
const int N = 400000;
int T,h,w,x[N],cnt[N << 1];
long long ans;
string s[N];
vector<int>sum[N],a[N],v,tmp[N];
int main(){
  cin.tie(0)->sync_with_stdio(0);
  cin >> T;
  while(T --){
    ans = 0;
    cin >> h >> w;
    for(int i = 0;i < h;i ++){
      cin >> s[i];
      a[i].resize(w + 1);
      for(int j = 0;j < w;j ++) a[i][j] = 1 - 2 * (s[i][j] == '.');//把 S 转换为数字
    }
    if(h > w){//H>W 时，交换行列
      for(int i = 0;i < h;i ++){
        tmp[i].resize(w + 1);
        for(int j = 0;j < w;j ++) tmp[i][j] = a[i][j];
      }
      for(int i = 0;i < w;i ++){
        a[i].resize(h + 1);
        for(int j = 0;j < h;j ++) a[i][j] = tmp[j][i];//行列下标互换
      }
      swap(h,w);//交换 H 和 W
    }
    for(int i = 0;i < h;i ++){//求每一列的前缀和
      sum[i].resize(w + 1);
      for(int j = 0;j < w;j ++) sum[i][j] = a[i][j] + (i ? sum[i - 1][j] : 0);
    }
    for(int i = 0;i < h;i ++){
      for(int j = i;j < h;j ++){//枚举 (u,d)=(i,j)
        for(int k = 0;k < w;k ++) x[k] = sum[j][k] - (i ? sum[i - 1][k] : 0);
        //把每一列 u 到 d 行的元素和当作一维数组，求其和为 0 的区间个数
        v.clear();//由于 x 的前缀和值域很大，需要记录桶需要清零的位置
        int sum = 0;cnt[N] = 1;//值域有负数，故将桶右移一段。桶记录 s[0]=0
        for(int k = 0;k < w;k ++){
          sum += x[k];//前缀和
          ans += cnt[N + sum] ++;//s[l-1]=s[i] 的个数累加进答案
          v.emplace_back(sum);
        }
        for(auto i : v) cnt[N + i] = 0;//清零桶使用过的部分
      }
    }
    printf("%lld\n",ans);
  }
  return 0;
}
```

---

### 题解 3：题解：AT_abc410_f [ABC410F] Balanced Rectangles

- 作者：sixwl（UID 1359650）
- 发布时间：2026-09-21 15:36
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ofciyaep

# 题目大意
给定由 `#` 和 `.` 组成的 $H\times W$ 网格，求满足矩形内 `#` 的数量等于 `.` 的数量的子矩形个数。

## 思路
把 `#` 看作 $+1$，`.` 看作 $-1$。子矩形内 `#` 和 `.` 数量相等等价于矩形内所有数总和为 $0$。

直接枚举四个边界复杂度太高。我们枚举上下边界，将这两行之间每一列的数值求和，压缩成一维数组。原问题转化为：在一维数组中统计和为 $0$ 的子数组数量，可以用前缀和 + 计数数组 $O(W)$ 求解。

优化：若 $H>W$，将矩阵转置，保证行数更小，减少上下边界枚举次数。

细节：前缀和会出现负数，设置偏移量 $\mathit{off}$ 将下标转为非负；不每次清空整个计数数组，用数组记录本次修改过的位置，仅重置这些位置，提升效率。

## 代码
~~~cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=300010;
const int M=600020;
char g[N];
int c[N],a[M],u[M];

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
    int T;
    cin>>T;
    while(T--){
        int h,w;
        cin>>h>>w;
        for(int i=0; i<h; i++){
            string s;
            cin>>s;
            for(int j=0; j<w; j++){
                g[i*w+j]=s[j];
            }
        }
        if(h>w){
            char t[N];
            for(int i=0; i<h; i++){
                for(int j=0; j<w; j++){
                    t[j*h+i]=g[i*w+j];
                }
            }
            swap(h,w);
            for(int i=0; i<h*w; i++){
            	g[i]=t[i];
			}
        }
        int ans=0;
        int off=300010;
        for(int i=1; i<=h; i++){
            for(int j=0; j<w; j++){
            	c[j]=0;
			}
            for(int d=i; d<=h; d++){
                for(int j=0; j<w; j++){
                    char ch=g[(d-1)*w+j];
                    c[j]+=(ch=='#') ?1 : -1;
                }
                int cur=0,id=0;
                a[off]++;
                u[id++]=off;
                for(int j=0; j<w; j++){
                    cur+=c[j];
                    int idx=cur+off;
                    ans+=a[idx];
                    if(a[idx]==0){
                        u[id++]=idx;
                    }
                    a[idx]++;
                }
                for(int k=0; k<id; k++){
                    a[u[k]]=0;
                }
            }
        }
        cout<<ans<<"\n";
    }
	return 0;
}
~~~

###### 第一次题解，求过……（超小声）谢谢各位管理员

---

### 题解 4：AT_abc410_f 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2025-06-14 21:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tc52if8q

考虑把 `#` 视为 $1$，`.` 视为 $-1$，这样就变成了计算有几个子矩形内的和为 $0$。

这个东西容易想到二维前缀和，但是二维前缀和有 $4$ 项，非常不好维护。于是考虑枚举子矩形的最左列和最右列，记子矩阵第 $i$ 行的和 $sum_i$，这样就变成了求有多少对 $(i,j)$，满足 $1\le j<i$ 且 $sum_i=sum_{j-1}$。只需要枚举右端点，用一个桶维护记录一下 $sum_i$ 出现次数就可以快速求出答案。

但是这么做的时间复杂度是 $O(nm^2)$ 的。若是构造数据 $n=1,m=3\times10^5$，便无法通过。于是 $n<m$ 的时候，我们考虑交换 $n,m$ 并把原数组向左转 $90^\circ$，就变成了 $O(n^2m)$。这种操作的最坏情况是 $n=m=\sqrt{3\times 10^5}$，此时时间复杂度为 $O(nm\sqrt{nm})$，可以通过。具体实现看代码。

```cpp
#include<bits/stdc++.h>
#pragma GCC optimize("O3")
using namespace std;
int n,m,vis[600005];
long long res;
void solve()
{
	vector<vector<char> >c;
	vector<vector<int> >sum;
	res=0;
	cin>>n>>m;
	if(n<m)//翻转数组
	{
		swap(n,m);
		c.resize(n+5);
		sum.resize(n+5);
		for(int i=1;i<=n;i++) c[i].resize(m+5),sum[i].resize(m+5);
		for(int i=1;i<=m;i++) for(int j=1;j<=n;j++) cin>>c[j][m-i+1];
	}
	else
	{
		c.resize(n+5);
		sum.resize(n+5);
		for(int i=1;i<=n;i++) c[i].resize(m+5),sum[i].resize(m+5);
		for(int i=1;i<=n;i++) for(int j=1;j<=m;j++) cin>>c[i][j];
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)//每一行前缀和
		{
			if(c[i][j]=='#') sum[i][j]=1;
			else sum[i][j]=-1;
			sum[i][j]+=sum[i][j-1];
		}
	}
	for(int i=1;i<=m;i++)
	{
		for(int j=i;j<=m;j++)//枚举子矩阵最左列和最右列
		{
			vis[300000]=1;//vis 表示桶，由于有负数所以要偏移一下，这里偏移 3e5
			int pre=0;
			for(int k=1;k<=n;k++)
			{
				int val=sum[k][j]-sum[k][i-1];
				pre+=val;
				res+=vis[pre+300000];
				vis[pre+300000]++;
			}
			pre=0;
			for(int k=1;k<=n;k++)//桶清空
			{
				int val=sum[k][j]-sum[k][i-1];
				pre+=val;
				vis[pre+300000]--;
			}
		}
	}
	cout<<res<<"\n";
	return;
}
int main()
{
	ios::sync_with_stdio(0);
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
}
```

---

### 题解 5：题解：AT_abc410_f [ABC410F] Balanced Rectangles

- 作者：xiao7_Mr_10_（UID 961149）
- 发布时间：2025-06-15 09:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/55ilyw41

实际上有一个很暴力的做法。

首先对一个序列做是很简单的，只需要赋值法将一个字符表示成 $-1$ 另一个表示成 $1$ 即可。然后等价查询所有和为 $0$ 的区间，这是好做的，用桶计数维护前缀和出现次数然后累加即可。

对于此题，我们大可以暴力枚举矩阵的行区间 $(i,j)$，表示处理第 $i$ 行到第 $j$ 行的信息。然后维护列一个和就可以转化为序列上的问题，就简单多了。

然后我们注意到 $H \times W \le 3\times10^5$，考虑经典结论 $\min(H,W) \le \sqrt{3\times10^5}$。只需要当行数 $H$ 大于列数 $W$ 的时候对矩阵做翻转就可以了。

时间复杂度是 $O(H^2W)$ 的，实际上最多是 $O(HW\sqrt{HW})$ 量级，可以通过。

实现细节提一下：首先由于和可能是负数所以需要加一个阈值防止访问负数下标，然后清空数组可以用一个栈把涉及修改的桶下标清零。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=3e5+5;
string s[N],b[N];
int n,m,t,sum[N],st[N],top,maxn=3e5,col[N<<1];
vector <int> a[N];
void work(){
	cin >> n >> m;
	for(int i = 1;i <= n;i++)cin >> s[i],s[i]=" "+s[i];
	if(n>m){
		for(int i = 1;i <= m;i++)b[i].resize(n+1);
		for(int i = 1;i <= n;i++)
			for(int j= 1;j <= m;j++)
				b[j][i]=s[i][j];
		swap(n,m);
		for(int i = 1;i <= n;i++)s[i]=b[i];
	}for(int i= 1;i <= n;i++)a[i].clear();
	for(int i = 1;i <= n;i++){
		a[i].clear(),a[i].push_back(0);
		for(int j = 1;j <= m;j++)a[i].push_back(s[i][j]=='#'?1:-1);
	}int ans=0;
	for(int i = 1;i <= n;i++){
		for(int j = 1;j <= m;j++)sum[j]=0;
		for(int j = i;j <= n;j++){
			for(int k = 1;k <= m;k++)sum[k]+=a[j][k];
			int cnt=0;top=0;col[maxn]=1,st[++top]=maxn;
			for(int k = 1;k <= m;k++){
				cnt+=sum[k];
				int id=maxn+cnt;
				ans+=col[id];
				if(!col[id])st[++top]=id;
				col[id]++;
			}
			while(top)col[st[top--]]=0;
		}
	}cout << ans << "\n";
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin >> t;
	while(t--)work();
	return 0;
}
//就是等于一半的个数
//可以类似根号分治
//n*m<=2e5=>min(n,m)<=sqrt(2e5)
//交换行列答案不变
//
 
```

---

### 题解 6：题解：AT_abc410_f [ABC410F] Balanced Rectangles

- 作者：P2441M（UID 1063026）
- 发布时间：2025-06-15 08:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/yp8xnmhq

## 题意

给定一个 $n\times m$ 的网格，每一格都是 `.` 或 `#`。求有多少非空子矩形，使得 `.` 和 `#` 个数相同。多测，$1\leq T\leq 2.5\times 10^4$，$1\leq nm\leq \sum{nm}\leq 3\times 10^5$。

## 题解

还是在比赛结束前 $10$ 分钟 rush 出来了。

把 `.` 视作 $-1$，`#` 视作 $1$，那问题就变为求有多少子矩形和为 $0$。

怎么做？二维感觉不好想，先考虑一维的情况。我们发现这个简单得要命，就是求 $pre[0,n]$ 中有多少二元组 $(i,j)(i<j)$ 满足 $s_i=s_j$，我们开一个 `map` 统计出现次数，一边计算 $pre$ 一边累加答案即可。

回到二维的情况。我们不难得到一种暴力的做法：枚举子矩形的行上下边界 $l,r$，然后令 $b_i=\sum_{j=l}^ra_{i,j}$，我们发现这样问题就退化成一维的情况了，时间复杂度 $\mathcal{O}(\sum{n^2m\log{m}})$。

然后就是比较典的东西了。若 $n\leq m$，我们就枚举上下边界，若 $n>m$，我们就枚举左右边界，时间复杂度 $\mathcal{O}(\sum{nm\min(n,m)\log{\max(n,m)}})$。而 $\min(n,m)\leq \sqrt{nm}$，所以这样子时间复杂度不超过 $\mathcal{O}(\sum{nm}\sqrt{nm}\log{nm})$。

然后某个唐诗就直接交了，吃了一发罚时。怎么会这么唐呢？？？

考虑优化。由于 $a_{i,j}\in\{-1,1\}$，所以子矩形和的值域为 $[-nm,nm]$，把 `map` 换成桶即可，清空时直接撤销即可保证复杂度。

时间复杂度 $\mathcal{O}(\sum{nm\min(n,m)})$。

## 代码

```cpp
#include <iostream>
#include <vector>
#include <string>
#include <map>

using namespace std;

#define lowbit(x) ((x) & -(x))
#define chk_min(x, v) (x) = min((x), (v))
#define chk_max(x, v) (x) = max((x), (v))
typedef long long ll;
typedef pair<int, int> pii;
const int N = 3e5 + 5, D = 3e5;

int t, n, m, cnt[N << 1];
ll ans;
string a[N];
vector<ll> s[N];
ll d[N];

int main() {
    ios::sync_with_stdio(0), cin.tie(0);
    cin >> t;
    while (t--) {
    	cin >> n >> m;
    	for (int i = 1; i <= n; ++i) cin >> a[i];
    	s[0].resize(m + 1);
    	for (int i = 0; i <= m; ++i) s[0][i] = 0;
    	for (int i = 1; i <= n; ++i) {
    		s[i].resize(m + 1);
    		s[i][0] = 0;
    		for (int j = 1; j <= m; ++j) s[i][j] = (a[i][j - 1] == '.' ? 1 : -1);
    	}
    	ans = 0;
    	if (n <= m) {
    		for (int l = 1; l <= n; ++l) {
    			for (int i = 1; i <= m; ++i) d[i] = 0;
    			for (int r = l; r <= n; ++r) { 
    				for (int i = 1; i <= m; ++i) d[i] += s[r][i];
    				cnt[D] = 1;
    				ll sum = 0;
    				for (int i = 1; i <= m; ++i) sum += d[i], ans += cnt[sum + D], ++cnt[sum + D];
    				sum = 0;
    				for (int i = 1; i <= m; ++i) sum += d[i], --cnt[sum + D];
    			}
    		}
    	} else {
    		for (int l = 1; l <= m; ++l) {
    			for (int i = 1; i <= n; ++i) d[i] = 0;
    			for (int r = l; r <= m; ++r) { 
    				for (int i = 1; i <= n; ++i) d[i] += s[i][r];
    				cnt[D] = 1;
    				ll sum = 0;
    				for (int i = 1; i <= n; ++i) sum += d[i], ans += cnt[sum + D], ++cnt[sum + D];
    				sum = 0;
    				for (int i = 1; i <= n; ++i) sum += d[i], --cnt[sum + D];
    			}
    		}
    	}
    	cout << ans << '\n';
    }
    return 0;
}
```

---

### 题解 7：题解：AT_abc410_f [ABC410F] Balanced Rectangles

- 作者：Union_Find（UID 958944）
- 发布时间：2025-06-15 09:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/epcq2p0e

看到这题，注意到 $n \times m \le 3\times10^5$。可是 AT 大部分题都是 $2\times10^5$，说明这题时间复杂度比较神秘。再注意到时限有 $3$ 秒，考虑根号算法。

我们不妨设 $n \le m$。首先令 `#` 表示 $1$，`.` 表示 $-1$。那么我们就是要找一个子矩阵满足权值和为 $0$。先预处理二维前缀和。

如果暴力枚举两个点的话是 $O(n^2m^2)$ 的，但是我们可以用桶。这个前提是我们要在一维的情况下。

这里我们枚举两个行，然后强制令子矩阵上下两条边是这两行。那么我们就可以把问题放在一维上，不难用桶 $O(m)$ 求出答案。

枚举上下两行是 $O(n^2)$ 的，处理一个是 $O(m)$ 的，时间复杂度是 $O(n^2m)$ 的，即 $O(nm \times n)$。注意到 $n \le m$，所以 $n \le \sqrt{3\times 10^5}$。如果 $n > m$，那么就沿对角线反转即可。时间复杂度就是 $O(nm \times \min(n,m))$。

注意如果用数组实现桶，里面不能有负数，可以都加上 $n\times m$。我因为这个吃了两发罚时。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define il inline
#define N 1000005
il int rd(){
	int s = 0, w = 1;
	char ch = getchar();
	for (;ch < '0' || ch > '9'; ch = getchar()) if (ch == '-') w = -1;
	for (;ch >= '0' && ch <= '9'; ch = getchar()) s = ((s << 1) + (s << 3) + ch - '0');
	return s * w;
}
int n, m, s[N], sav[N], t[N];
ll ans;
char S[N];
il int id(int i, int j){return (!i || !j) ? 0 : (i - 1) * m + j;}
signed Main(){
	n = rd(), m = rd(), ans = 0;
	for (int i = 1; i <= n; i++){
		scanf ("%s", S + 1);
		for (int j = 1; j <= m; j++) s[id(i, j)] = s[id(i - 1, j)] + s[id(i, j - 1)] - s[id(i - 1, j - 1)] + (S[j] == '#' ? 1 : -1);
	}
	if (n > m){
		for (int i = 1; i <= n * m; i++) sav[i] = s[i];
		for (int i = 1; i <= n; i++) for (int j = 1; j <= m; j++) s[(j - 1) * n + i] = sav[id(i, j)];
		swap(n, m);
	}
	for (int l = 1; l <= n; l++) for (int r = l; r <= n; r++){
		for (int i = 1; i <= m; i++) t[s[id(r, i - 1)] - s[id(l - 1, i - 1)] + n * m]++, ans += t[s[id(r, i)] - s[id(l - 1, i)] + n * m];
		for (int i = 1; i <= m; i++) t[s[id(r, i - 1)] - s[id(l - 1, i - 1)] + n * m]--;
	}
	printf ("%lld\n", ans);
	return 0;
}
signed main(){
	for (int T = rd(); T--;) Main();
	return 0;
}

```

---

### 题解 8：题解：AT_abc410_f [ABC410F] Balanced Rectangles

- 作者：Exscallop64_（UID 732034）
- 发布时间：2025-06-15 17:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1wd3ypbw

本题解参考了部分官方题解。

## 题目简述

给定一个 $n \times m$ 的字符矩阵，仅由 `#` 和 `.` 组成，$a_{i,j}$ 表示第 $i$ 行第 $j$ 列的字符。

请计算四元组 $(lx, rx, ly, ry)$ 的数量，满足以下要求：

+ $1 \le lx \le rx \le n$，$1 \le ly \le ry \le m$。

+ $\sum\limits_{i=lx}^{rx} \sum\limits_{j=ly}^{ry} [a_{i,j}=$`#`$] = \sum\limits_{i=lx}^{rx} \sum\limits_{j=ly}^{ry} [a_{i,j}=$`.`$]$。

## 思路

先转换题意，并定义矩阵 $x$，若 $a_{i,j}=$ `.`，则 $x_{i,j} = 1$ 否则为 $-1$。

因此第二个要求即为 $\sum\limits_{i=lx}^{rx} \sum\limits_{j=ly}^{ry} x_{i,j} = 0$。

此时我们显然可以暴力枚举 $lx,rx,ry$，计算有多少个 $ly$，令 $sum_{i} = \sum\limits_{x=lx}^{rx} x_{x,i}$，即对于 $ry$ 计算有多少 $ly$ 满足 $sum_{ry}-sum_{ly-1}=0$，这个问题很经典，与 agc023_a 类似。

那么，我们的复杂度是否是 $O(n^2m)$ 呢，我们分两种情况讨论。

1. $n \le m$：因为 $nm \le 3 \times 10^5$，所以 $n \le \lfloor\sqrt{3 \times 10^5}\rfloor = 547$，$n = m$ 时最坏，此时复杂度为 $O((\sqrt{nm})^2 \times \sqrt{nm}) = O(nm\sqrt{nm})$。

2. $n > m$，可以发现，我们将矩阵旋转 $90$ 度，不影响答案，此时我们要求 $m$ 行 $n$ 列的矩阵的答案，且 $m > n$，此时的复杂度与情况 $1$ 相同。

综上，再加上一个 `map` 的复杂度，我们的复杂度只有 $O(nm\sqrt{nm}\log \max(n,m))$，与 P8572 很像（记得卡卡常）。

突然想到了我老师曾经讲根号分治时的话：

> **你永远想不到有多暴力**。

```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;
using pii = pair<int, int>;

int n, m;

void Solve(){
  cin >> n >> m;
  char ch;
  vector<vector<int>> a(min(n, m) + 1, vector<int>(max(n, m) + 1));
  if(n <= m){
  	for(int i = 1; i <= n; i++){
  	  for(int j = 1; j <= m; j++){
  	    cin >> ch;
		a[i][j] = ch == '.' ? 1 : -1;	
	  }	
	}
  }else{
  	for(int i = 1; i <= n; i++){
  	  for(int j = 1; j <= m; j++){
  	    cin >> ch;
		a[j][i] = ch == '.' ? 1 : -1;	
	  }	
	}
	n ^= m, m ^= n, n ^= m;
  }
  for(int j = 1; j <= m; j++){
  	for(int i = 1; i <= n; i++){
  	  a[i][j] += a[i - 1][j];	
	}
  }
  unordered_map<int, int> cnt;
  ll ans = 0;
  for(int lx = 1; lx <= n; lx++){
  	for(int rx = lx; rx <= n; rx++){
  	  cnt[0] = 1;
  	  int sum = 0;
  	  for(int i = 1; i <= m; i++){
  	  	sum += a[rx][i] - a[lx - 1][i];
  	    ans += cnt[sum];
		cnt[sum]++;	
	  }	
	  cnt.clear();
	}
  }
  cout << ans << "\n";
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  int T;
  for(cin >> T; T; Solve(), T--){
  }
  return 0;
}
``````

---

### 题解 9：题解：AT_abc410_f [ABC410F] Balanced Rectangles

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-06-15 16:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4ldtaq18

很有意思的统计题啊。



---

看到网格大小就可以往根号分治的角度去思考了。以下令 $n=H\times W$，时间复杂度很可能是 $O(n\sqrt n)$。

看到数量统计可以往前缀和的角度去思考问题。计算以每一个格子为右下角的 `#` 和 `.` 的**数量差**。

考虑枚举矩形的上界、下界。在此基础上利用前缀和判断可得矩形的两种字符的数量。比如说：

$$
\begin{bmatrix}
 \dots & \dots & \dots & \dots & \dots \\
 \color{red} \# & \color{red} \# & \color{red}. & \color{red}. & \color{red}. \\
 \color{red}. & \color{red}. & \color{red} \# & \color{red}. & \color{red} \# \\
 \color{red}. & \color{red}. & \color{red} \# & \color{red}. & \color{red}. \\
 \color{red}. & \color{red} \# & \color{red}. & \color{red}. & \color{red} \# \\
 \dots & \dots & \dots & \dots & \dots            
\end{bmatrix}
$$

这个时候，我们确定了上下界就扫描每一列的差。考虑用前缀和计算得每一小纵列的情况。比如说计算第 $2$ 列至第 $3$ 列红色区域的情况，可以按照计算出来的 $[1,3]$ 列的红色部分和 $[1,1]$ 列的红色部分作差得到，通过用数组累计前缀和中某一数的出现次数可做到局部线性。

在短边上枚举上下界，再在长边上累计前缀和，可做到 $O(n\sqrt n)$。


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

int n,m;
//map<int,map<int,char> > str;
char str[557][300050];
//map<int,map<int,int> > qzh;	//前缀和数组  
int qzh[557][300050];
//map<int,int> cal;	//计算使用器  
int cal[7*114514];
void solve(){
	int include13=0; 
	cin>>n>>m;
	if(n>m){
		for(int i=1;i<=n;i++){
			for(int j=1;j<=m;j++){
				cin>>str[j][i];
			}
		}
		swap(m,n);
//		cout<<"谭总的世界-007"<<endl;
//		for(int i=1;i<=n;i++){
//			for(int j=1;j<=m;j++){
//				cout<<str[i][j];
//			}
//			cout<<endl;
//		}
	} 
	else{
		for(int i=1;i<=n;i++){
			for(int j=1;j<=m;j++){
				cin>>str[i][j];
			}
		} 
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			qzh[i][j]=qzh[i][j-1]+qzh[i-1][j]-qzh[i-1][j-1]+(str[i][j]=='#'?(1):(-1));
		}
	}
//	for(int i=1;i<=n;i++){
//		for(int j=1;j<=m;j++){
//			cout<<qzh[i][j]<<' ';
//		}
//		cout<<endl;
//	}
//	cout<<endl;
	for(int i=1;i<=n;i++){
		for(int j=i;j<=n;j++){
			//行的范围是 [1,n];
			for(int k=0;k<=m;k++){
				int now=qzh[j][k]-qzh[i-1][k];
				include13+=cal[now+3*114514];
				cal[now+3*114514]++;
			} 
			for(int k=0;k<=m;k++){
				int now=qzh[j][k]-qzh[i-1][k];
				cal[now+3*114514]=0;
			}
		}
	}
//	cout<<n<<' '<<m<<endl;
	cout<<include13<<endl;
	return;
}
signed main(){
	int T;
	cin>>T;
	while(T--)	solve();
	return 0;
}//ABC410F 
```

---

### 题解 10：题解[ABC410F] Balanced Rectangles

- 作者：zhangbo1000（UID 760291）
- 发布时间：2025-06-15 13:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lurrfpyi

首先翻转下矩阵显然不影响答案，所以接下来默认 $H\le W$。

先做一步容易想到的转化：把所有 `#` 改成 $1$，`.` 改为 $-1$，问题就变成了统计多少个子矩阵和为 $0$。

明显需要前缀和，但是如果直接打一个二维前缀和，计算区间和涉及四个数，仍不方便统计答案。

于是考虑枚举矩阵竖直长度转化为区间问题再求和，这是简单的：区间和为 $0$ 意味着开头结尾前缀和相同，记录下每种前缀和的数量然后统计答案即可，注意，由于矩阵的数都是 $1$ 或 $-1$，因此和不超过 $HW$，不小于 $-HW$，我们可以简单的使用数组统计而不是 STL 容器（如 `std::map`）。

这样做是 $O(H^2W)$ 的，看起来能卡到 $(3\times10^5)^2=9\times 10^{10}$。

但是由于前面我们规定了 $H\le W$，所以实际上有 $H\le \sqrt{HW}$，因此复杂度为 $O(HW\sqrt{HW})$，最大大概 $1.7\times 10^8$，能过。

相信大佬们还有更优的做法，相信有人能卡常数用 `map` 强拆此题，但这些并不是本题解讨论内容，~~那我搁这说什么。~~

[代码和评测记录。](https://atcoder.jp/contests/abc410/submissions/66797513)

---

### 题解 11：题解：AT_abc410_f [ABC410F] Balanced Rectangles

- 作者：Redshift_Shine（UID 475403）
- 发布时间：2025-06-15 07:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/op6ii3mc

## 前言

这个相比于 E 来说就是纯纯的式。

## 题解

矩形内部两元素数量相等，一眼正负号矩阵，直接转换为 $1$ 和 $-1$ 计算前缀和，然后搞点神奇数据结构把时间控制在 $O(HW\log HW)$ 之内？不。大错特错。不要被看似高级的想法冲昏了头脑。你要仔细思考一下，如果这道题想考你的暴力实现呢？

题目保证 $\sum HW\le 3\times 10^5$，不妨假设最坏情况，即 $HW=3\times 10^5$，有没有一个运算量合理且容易实现的算法？有的兄弟，有的，我们直接~~钦定~~选定 $H$ 边或者 $W$ 边暴力地对于每个区间计算满足有一条边就是这个区间的矩形的数量即可。

啊？那不会被卡到 $O((HW)^2)$ 吗？不不不。你要思考一下，随便选定显然是愚蠢的。我们要选短的那一边。这样计算量是 $O(HW\min(H,W))$。显然 $\min(H,W)$ 的最大值是 $\sqrt{HW}$。那么时间复杂度就是 $O(HW\sqrt{HW})$。

对于每个区间，维护一个桶进行操作即可。桶需要用懒标记清空。不要想着用 STL，那玩意不是巨大常数就是带个 $\log$，会直接让你的代码过不去。

## 代码

```c++
// #define Redshift_Debug
#ifdef Redshift_Debug
#define debug(...) fprintf(stderr, __VA_ARGS__)
#include <chrono>
#else
#define debug(...)
#endif
#include <cstdio>
#include <iostream>
#include <vector>
using namespace std;
const int N = 3e5 + 10;
int n, m, tidx;
vector<vector<int>> a;
int tbuc[N << 1], *buc = tbuc + N;
int tvis[N << 1], *vis = tvis + N;
char ch;
using ll = long long;
ll res;
void init_global()
{
	cin.tie(0);
	cout.tie(0);
	ios::sync_with_stdio(0);
}
void init_local()
{
	res = 0;
	cin >> n >> m;
	if (n >= m)
	{
		a.assign(n, vector<int>(m + 1));
		for (auto &i : a)
		{
			for (int j = 1; j <= m; j++)
			{
				cin >> ch;
				if (ch == '#')
					i[j] = 1;
				else
					i[j] = -1;
				i[j] += i[j - 1];
			}
		}
	}
	else
	{
		swap(n, m);
		a.assign(n, vector<int>(m + 1));
		for (int j = 1; j <= m; j++)
		{
			for (int i = 0; i < n; i++)
			{
				cin >> ch;
				if (ch == '#')
					a[i][j] = 1;
				else
					a[i][j] = -1;
				a[i][j] += a[i][j - 1];
			}
		}
	}
}
void run()
{
	for (int i = 0; i < m; i++)
	{
		for (int j = i + 1; j <= m; j++)
		{
			vis[0] = tidx;
			buc[0] = 1;
			for (int k = 0, sm = 0; k < n; k++)
			{
				sm += a[k][j] - a[k][i];
				if (vis[sm] != tidx)
					vis[sm] = tidx, buc[sm] = 0;
				res += buc[sm];
				buc[sm]++;
			}
			tidx++;
		}
	}
	cout << res << '\n';
}
int main()
{
#ifdef Redshift_Debug
	auto st = chrono::high_resolution_clock::now();
#endif
	int T = 1;
	init_global();
	cin >> T;
	while (T--)
	{
		init_local();
		run();
	}
#ifdef Redshift_Debug
	auto ed = chrono::high_resolution_clock::now();
	fprintf(stderr, "%.9lf\n", (ed - st).count() / 1e9);
#endif
}
```

---

